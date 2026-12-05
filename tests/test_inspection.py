# SPDX-License-Identifier: BSD-2-Clause
""" Tests for the inspection module. """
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

import os
import shutil

import pytest

from specitems.inspection import (ScopeResult, ScopeState, check_scope,
                                  check_inspection_subjects, find_ranges,
                                  item_digest, locate_scope,
                                  reference_directories, scope_name,
                                  update_inspection_subjects)
from specitems.items import EmptyItemCache, Item, ItemCache, SpecTypeProvider

from .util import create_item_cache_config


def _setup(tmpdir):
    config = create_item_cache_config(tmpdir, "spec-inspection")
    cache = ItemCache(config, type_provider=SpecTypeProvider({}))
    source = os.path.join(tmpdir, "source")
    shutil.copytree(
        os.path.join(os.path.dirname(__file__), "inspection-source"), source)
    return cache, source


def _states(item, directory_of):
    return [(result.state, result.scope)
            for result in check_inspection_subjects(item, directory_of)]


def test_item_digest():
    data = {
        "SPDX-License-Identifier": "a",
        "copyrights": ["b"],
        "enabled-by": True,
        "links": []
    }
    item = Item(EmptyItemCache(), "/a", data)
    digest = item_digest(item)
    data["copyrights"] = ["c"]
    assert item_digest(item) == digest
    assert item_digest(item, ("SPDX-License-Identifier", )) != digest


def test_inspection(tmpdir):
    cache, source = _setup(tmpdir)
    item = cache["/check/scopes"]
    directories = {"/ref/source": source}

    def _directory_of(target):
        return directories.get(target.uid)

    assert _states(item, _directory_of) == [
        (ScopeState.NOT_BASELINED, "file a.txt"),
        (ScopeState.NOT_BASELINED, "file b.txt lines 2:3"),
        (ScopeState.NOT_BASELINED, "file b.txt lines 4:4"),
        (ScopeState.NOT_BASELINED, "item"),
    ]
    assert update_inspection_subjects(item, _directory_of, False) == 4
    assert update_inspection_subjects(item, _directory_of, False) == 0
    results = check_inspection_subjects(item, _directory_of)
    assert [result.state for result in results] == [ScopeState.VALID] * 4
    assert str(results[1]) == ("VALID /ref/source file b.txt lines 2:3: "
                               "the digest matches")

    # Move the content of the content anchored scope and change the content
    # of the line anchored scope.
    b_txt = os.path.join(source, "b.txt")
    with open(b_txt, "w", encoding="utf-8") as dst:
        dst.write("zero\none\ntwo\nthree\nfour\nfive\n")
    results = check_inspection_subjects(item, _directory_of)
    assert [result.state for result in results] == [
        ScopeState.VALID, ScopeState.VALID, ScopeState.STALE, ScopeState.VALID
    ]
    assert results[1].detail == "the digest matches at lines 3:4"
    assert results[2].detail.startswith("expected ")
    assert update_inspection_subjects(item, _directory_of, False) == 1
    link = next(item.links_to_parents("inspection-subject"))
    assert link["scopes"][1]["ranges"] == [[3, 4]]
    assert _states(item, _directory_of)[2][0] == ScopeState.STALE
    assert update_inspection_subjects(item, _directory_of, True) == 1
    assert _states(item, _directory_of)[2][0] == ScopeState.VALID

    # Change the content of the content anchored scope.
    with open(b_txt, "w", encoding="utf-8") as dst:
        dst.write("zero\none\nTWO\nthree\nfour\nfive\n")
    assert _states(item, _directory_of)[1][0] == ScopeState.STALE

    # Add an attribute to the inspected item which the digest does not cover.
    document = cache["/ref/document"]
    document.data["x"] = "y"
    assert _states(item, _directory_of)[3][0] == ScopeState.STALE
    excluded_keys = ("SPDX-License-Identifier", "copyrights", "x")
    results = check_inspection_subjects(item, _directory_of, excluded_keys)
    assert results[3].state == ScopeState.VALID
    del document.data["x"]

    # Change the inspected item.
    document.data["title"] = "Other"
    assert _states(item, _directory_of)[3][0] == ScopeState.STALE

    # Remove the content.
    os.remove(b_txt)
    assert _states(item, _directory_of)[1:3] == [
        (ScopeState.LOST, "file b.txt lines 3:4"),
        (ScopeState.LOST, "file b.txt lines 4:4"),
    ]
    assert update_inspection_subjects(item, _directory_of, True) == 1

    # Remove the directory.
    del directories["/ref/source"]
    results = check_inspection_subjects(item, _directory_of)
    assert results[0].state == ScopeState.NOT_CHECKED
    assert results[0].detail == "the directory of /ref/source is not present"
    directories["/ref/source"] = os.path.join(source, "nix")
    assert _states(item, _directory_of)[0][0] == ScopeState.NOT_CHECKED
    assert update_inspection_subjects(item, _directory_of, True) == 0


def test_locate_scope_invalid():
    item = Item(EmptyItemCache(), "/a", {})
    with pytest.raises(ValueError, match="cannot locate a scope of kind 'x'"):
        locate_scope({"scope": "x"}, item, lambda _: None)


def test_find_ranges():
    lines = [b"a", b"b"]
    assert find_ranges(lines, [(1, 1)], "x") is None


def test_scope_name():
    assert scope_name({"scope": "item"}) == "item"
    assert scope_name({
        "scope": "file",
        "file": "f",
        "ranges": [[1, 2], [4, 4]]
    }) == "file f lines 1:2,4:4"


def test_scope_result():
    result = ScopeResult(ScopeState.NOT_CHECKED, "/a", "item", "b")
    assert str(result) == "NOT CHECKED /a item: b"


def test_reference_directories(tmpdir):
    config = Item(EmptyItemCache(), "/config",
                  {"reference-directories": {
                      "/a": "b",
                      "/c": "/d"
                  }})
    directory_of = reference_directories(config, str(tmpdir))
    assert directory_of(Item(EmptyItemCache(), "/a",
                             {})) == os.path.join(str(tmpdir), "b")
    assert directory_of(Item(EmptyItemCache(), "/c", {})) == "/d"
    assert directory_of(Item(EmptyItemCache(), "/e", {})) is None
    directory_of = reference_directories(Item(EmptyItemCache(), "/x", {}),
                                         str(tmpdir))
    assert directory_of(Item(EmptyItemCache(), "/a", {})) is None


def _file_scope(ranges, anchor="line", digest=None):
    return {
        "scope": "file",
        "file": "b.txt",
        "anchor": anchor,
        "hash": digest,
        "ranges": ranges
    }


def test_inspection_ranges(tmpdir):
    cache, source = _setup(tmpdir)
    target = cache["/ref/source"]

    def _directory_of(_target):
        return source

    for ranges in ([[4, 6]], [[3, 2]], [[1]], [], [[0, 1]]):
        scope = _file_scope(ranges)
        assert locate_scope(scope, target, _directory_of) == (None, None)
        scope["hash"] = "x"
        assert check_scope(
            scope, target,
            _directory_of) == (ScopeState.LOST,
                               "the inspected content does not exist")
    item = cache["/check/scopes"]
    scope = next(item.links_to_parents("inspection-subject"))["scopes"][1]
    scope["ranges"] = [[1]]
    scope["hash"] = "x"
    result = check_inspection_subjects(item, _directory_of)[1]
    assert (result.state, result.scope) == (ScopeState.LOST,
                                            "file b.txt lines 1")
    digest, ranges = locate_scope(_file_scope([[4, 5]]), target, _directory_of)
    assert ranges == [(4, 5)]

    # The content of a content anchored scope moves before the recorded
    # lines, which are beyond the end of the file.
    with open(os.path.join(source, "b.txt"), "w", encoding="utf-8") as dst:
        dst.write("four\nfive\n")
    scope = _file_scope([[4, 5]], "content", digest)
    assert locate_scope(scope, target, _directory_of) == (digest, [(1, 2)])
    scope["anchor"] = "line"
    assert locate_scope(scope, target, _directory_of) == (None, None)


def test_inspection_symbolic_link(tmpdir):
    cache, source = _setup(tmpdir)
    target = cache["/ref/source"]
    os.symlink("b.txt", os.path.join(source, "c.txt"))

    def _directory_of(_target):
        return source

    scope = {"scope": "file", "file": "c.txt", "hash": None, "ranges": None}
    digest, _ = locate_scope(scope, target, _directory_of)
    with open(os.path.join(source, "b.txt"), "w", encoding="utf-8") as dst:
        dst.write("other\n")
    assert locate_scope(scope, target, _directory_of)[0] != digest
