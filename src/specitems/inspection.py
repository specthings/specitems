# SPDX-License-Identifier: BSD-2-Clause
""" Provides the digests and the check of inspected scopes. """
# Copyright (C) 2026 embedded brains GmbH & Co. KG
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions
# are met:
# 1. Redistributions of source code must retain the above copyright
#    notice, this list of conditions and the following disclaimer.
# 2. Redistributions in binary form must reproduce the above copyright
#    notice, this list of conditions and the following disclaimer in the
#    documentation and/or other materials provided with the distribution.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
# ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE
# LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
# CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
# SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
# INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
# CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
# ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.

import base64
from dataclasses import dataclass
import enum
import hashlib
import os
from typing import Callable

from .items import Item, data_digest, link_is_enabled

#: The item data keys which the digest of an item scope does not cover.  A
#: copyright year bump does not change the inspected content.
ITEM_DIGEST_EXCLUDED_KEYS = ("SPDX-License-Identifier", "copyrights")

#: The line ranges of a file scope.  Each range is a pair of the first and the
#: last line.  The first line of a file has the number one.
Ranges = list[tuple[int, int]]

#: Maps the target of an inspection subject link to its directory, or to None
#: if the target has no directory.
DirectoryOf = Callable[[Item], str | None]


class ScopeState(enum.Enum):
    """ This class represents the state of an inspected scope. """

    VALID = "valid"
    STALE = "stale"
    LOST = "lost"
    NOT_BASELINED = "not baselined"
    NOT_CHECKED = "not checked"


@dataclass(frozen=True)
class ScopeResult:
    """ This class represents the check result of one inspected scope. """

    state: ScopeState
    uid: str
    scope: str
    detail: str

    def __str__(self) -> str:
        return f"{self.state.value.upper()} {self.uid} {self.scope}" \
            f": {self.detail}"


def item_digest(
        item: Item,
        excluded_keys: tuple[str, ...] = ITEM_DIGEST_EXCLUDED_KEYS) -> str:
    """
    Return the digest of the item which an item scope covers.

    Args:
        item: The inspected item.
        excluded_keys: The item data keys which the digest does not cover.
    """
    return data_digest({
        key: value
        for key, value in item.data.items() if key not in excluded_keys
    })


def scope_ranges(scope: dict) -> Ranges:
    """ Return the line ranges of the file scope. """
    return [(int(begin), int(last)) for begin, last in scope["ranges"]]


def lines_digest(lines: list[bytes], ranges: Ranges) -> str:
    """
    Return the digest of the line ranges.

    The digest is the digest of hash_file_lines() for the lines of the file.
    """
    state = hashlib.sha512()
    for begin, last in ranges:
        state.update(b"\n".join(lines[begin - 1:last]))
    return base64.urlsafe_b64encode(state.digest()).decode("ascii")


def find_ranges(lines: list[bytes], ranges: Ranges,
                digest: str) -> Ranges | None:
    """
    Return the ranges shifted by the nearest offset which matches the digest,
    or None if no offset matches.
    """
    first = min(begin for begin, _ in ranges)
    last = max(last for _, last in ranges)
    offsets = sorted(range(1 - first, len(lines) - last + 1), key=abs)
    for offset in offsets:
        moved = [(begin + offset, end + offset) for begin, end in ranges]
        if lines_digest(lines, moved) == digest:
            return moved
    return None


def scope_name(scope: dict) -> str:
    """ Return the name of the file or item scope. """
    if scope["scope"] == "item":
        return "item"
    if scope["ranges"] is None:
        return f"file {scope['file']}"
    ranges = ",".join(":".join(str(number) for number in line_range)
                      for line_range in scope["ranges"])
    return f"file {scope['file']} lines {ranges}"


def _directory(target: Item, directory_of: DirectoryOf) -> str | None:
    directory = directory_of(target)
    if directory is None or not os.path.isdir(directory):
        return None
    return directory


def _valid_ranges(scope: dict) -> Ranges | None:
    if not scope["ranges"]:
        return None
    ranges: Ranges = []
    for line_range in scope["ranges"]:
        if len(line_range) != 2:
            return None
        begin, last = int(line_range[0]), int(line_range[1])
        if begin < 1 or last < begin:
            return None
        ranges.append((begin, last))
    return ranges


def _file_digest(scope: dict,
                 directory: str) -> tuple[str | None, Ranges | None]:
    path = os.path.join(directory, scope["file"])
    if not os.path.isfile(path):
        return None, None
    with open(path, "rb") as src:
        data = src.read()
    if scope["ranges"] is None:
        digest = hashlib.sha512(data).digest()
        return base64.urlsafe_b64encode(digest).decode("ascii"), None
    ranges = _valid_ranges(scope)
    if ranges is None:
        return None, None
    lines = data.splitlines()
    digest_or_none: str | None = None
    if max(last for _, last in ranges) <= len(lines):
        digest_or_none = lines_digest(lines, ranges)
    expected = scope["hash"]
    if scope["anchor"] == "content" and expected not in (None, digest_or_none):
        moved = find_ranges(lines, ranges, expected)
        if moved is not None:
            return expected, moved
    if digest_or_none is None:
        return None, None
    return digest_or_none, ranges


def locate_scope(
    scope: dict,
    target: Item,
    directory_of: DirectoryOf,
    excluded_keys: tuple[str, ...] = ITEM_DIGEST_EXCLUDED_KEYS
) -> tuple[str | None, Ranges | None]:
    """
    Return the digest of the inspected content, or None if it is absent, and
    the line ranges which the content covers in the file.

    Args:
        scope: The file or item scope.
        target: The target of the inspection subject link.
        directory_of: Maps the target to its directory.
        excluded_keys: The item data keys which the digest of an item scope
            does not cover.

    Raises:
        ValueError: The scope is neither a file nor an item scope.
    """
    kind = scope["scope"]
    if kind == "item":
        return item_digest(target, excluded_keys), None
    if kind != "file":
        raise ValueError(f"cannot locate a scope of kind '{kind}'")
    directory = _directory(target, directory_of)
    if directory is None:
        return None, None
    return _file_digest(scope, directory)


def check_scope(
    scope: dict,
    target: Item,
    directory_of: DirectoryOf,
    excluded_keys: tuple[str, ...] = ITEM_DIGEST_EXCLUDED_KEYS
) -> tuple[ScopeState, str]:
    """
    Return the state of the file or item scope and its detail.

    Args:
        scope: The file or item scope.
        target: The target of the inspection subject link.
        directory_of: Maps the target to its directory.
        excluded_keys: The item data keys which the digest of an item scope
            does not cover.
    """
    if scope["scope"] == "file" and _directory(target, directory_of) is None:
        return (ScopeState.NOT_CHECKED,
                f"the directory of {target.uid} is not present")
    expected = scope["hash"]
    if expected is None:
        return ScopeState.NOT_BASELINED, "no digest is recorded"
    actual, ranges = locate_scope(scope, target, directory_of, excluded_keys)
    if actual is None:
        return ScopeState.LOST, "the inspected content does not exist"
    if actual != expected:
        return ScopeState.STALE, f"expected {expected} but got {actual}"
    detail = "the digest matches"
    if ranges is not None and ranges != scope_ranges(scope):
        moved = ",".join(f"{begin}:{last}" for begin, last in ranges)
        detail = f"{detail} at lines {moved}"
    return ScopeState.VALID, detail


def check_inspection_subjects(
    item: Item,
    directory_of: DirectoryOf,
    excluded_keys: tuple[str, ...] = ITEM_DIGEST_EXCLUDED_KEYS
) -> list[ScopeResult]:
    """
    Return the check results of the scopes of the inspection subject links of
    the item.

    Args:
        item: The item with the inspection subject links.
        directory_of: Maps the target of an inspection subject link to its
            directory.
        excluded_keys: The item data keys which the digest of an item scope
            does not cover.
    """
    results: list[ScopeResult] = []
    for link in item.links_to_parents("inspection-subject",
                                      is_link_enabled=link_is_enabled):
        for scope in link["scopes"]:
            state, detail = check_scope(scope, link.item, directory_of,
                                        excluded_keys)
            results.append(
                ScopeResult(state, link.item.uid, scope_name(scope), detail))
    return results


def update_inspection_subjects(item: Item, directory_of: DirectoryOf,
                               renew: bool) -> int:
    """
    Record the current digests in the scopes of the inspection subject links of
    the item.

    A scope without a digest gets the digest of its content.  The lines of a
    content anchored scope whose content moved follow the content.  A renewal
    also records the digest of changed content, so it states a new inspection
    of the item.  A scope whose content is absent stays unchanged.

    Args:
        item: The item with the inspection subject links.
        directory_of: Maps the target of an inspection subject link to its
            directory.
        renew: If true, then the digest of changed content is recorded.

    Returns:
        The count of the changed scopes.
    """
    count = 0
    for link in item.links_to_parents("inspection-subject",
                                      is_link_enabled=link_is_enabled):
        for scope in link["scopes"]:
            digest, ranges = locate_scope(scope, link.item, directory_of)
            if digest is None:
                continue
            changed = False
            if digest != scope["hash"] and (renew or scope["hash"] is None):
                scope["hash"] = digest
                changed = True
            if digest == scope["hash"] and ranges is not None and (
                    ranges != scope_ranges(scope)):
                scope["ranges"] = [list(line_range) for line_range in ranges]
                changed = True
            count += int(changed)
    return count


def reference_directories(config: Item, directory: str) -> DirectoryOf:
    """
    Return the map from a reference to its directory which the tool
    configuration states.

    Args:
        config: The tool configuration item.
        directory: The directory of the configuration file.
    """
    directories = {
        uid: os.path.normpath(os.path.join(directory, path))
        for uid, path in config.get("reference-directories", {}).items()
    }

    def _directory_of(target: Item) -> str | None:
        return directories.get(target.uid)

    return _directory_of
