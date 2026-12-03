# SPDX-License-Identifier: BSD-2-Clause
""" Provides a command line interface to update the inspection digests. """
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

import contextlib
import logging
import sys

from .cliutil import create_config, get_arguments
from .inspection import reference_directories, update_inspection_subjects
from .items import Item, ItemCache, ItemCacheConfig, link_is_enabled
from .specconfig import (add_inline_items, create_type_provider,
                         find_config_file, load_config_item)


def _has_inspection_subjects(item: Item) -> bool:
    return any(
        item.links_to_parents("inspection-subject",
                              is_link_enabled=link_is_enabled))


def cliupdatedigests(argv: list[str] = sys.argv) -> int:
    """
    Record the current digests in the scopes of the inspection subject links.

    Without a UID, the command records the digest of each scope which has
    none, and the lines of each content anchored scope whose content moved.
    For each UID, it also records the digest of changed content.  A UID
    therefore states a new inspection of the item.
    """

    def _add_arguments(parser):
        parser.add_argument("--config-file",
                            help="the configuration file of the tree, by "
                            "default the file specitems.yml of the current "
                            "directory or of a parent directory")
        parser.add_argument("uids",
                            nargs="*",
                            metavar="UID",
                            help="the UID of an item which was inspected "
                            "again")

    args = get_arguments(argv[1:],
                         description=cliupdatedigests.__doc__,
                         add_arguments=(_add_arguments, ))
    type_provider = create_type_provider()
    try:
        config = load_config_item(args.config_file, type_provider)
    except (FileNotFoundError, ValueError) as err:
        logging.error("%s", err)
        return 1
    directory = str(find_config_file(args.config_file).parent)
    directory_of = reference_directories(config, directory)
    with contextlib.chdir(directory):
        item_cache = ItemCache(create_config(config["item-cache"],
                                             ItemCacheConfig),
                               type_provider=type_provider)
        add_inline_items(config, item_cache)
        if args.uids:
            items: list[Item] = []
            for uid in args.uids:
                item = item_cache.get(uid)
                if item is None or not _has_inspection_subjects(item):
                    logging.error(
                        "%s: there is no item with inspection subject links",
                        uid)
                    return 1
                items.append(item)
        else:
            items = [
                item for item in item_cache.values()
                if _has_inspection_subjects(item)
            ]
        for item in items:
            count = update_inspection_subjects(item, directory_of,
                                               bool(args.uids))
            if count:
                item.save()
            logging.info("%s: recorded %d digests", item.uid, count)
    return 0
