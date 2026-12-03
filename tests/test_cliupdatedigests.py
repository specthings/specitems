# SPDX-License-Identifier: BSD-2-Clause
""" Tests for the cliupdatedigests module. """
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

from specitems.cliupdatedigests import cliupdatedigests
from specitems.items import load_data

_CONFIG = """SPDX-License-Identifier: CC-BY-SA-4.0 OR BSD-2-Clause
copyrights:
- Copyright (C) 2026 embedded brains GmbH & Co. KG
enabled-by: true
item-cache:
  paths:
  - spec
links: []
reference-directories:
  /ref/source: source
tasks: []
type: tool-config
"""


def _scopes(tmp_path):
    data = load_data(str(tmp_path / "spec" / "check" / "scopes.yml"))
    return [
        scope["hash"] for link in data["links"] for scope in link["scopes"]
    ]


def _run(tmp_path, argv):
    log_file = tmp_path / "log.txt"
    status = cliupdatedigests(argv + ["--log-file", str(log_file)])
    log = log_file.read_text(encoding="utf-8")
    log_file.unlink()
    return status, log


def test_cliupdatedigests(tmp_path):
    base = os.path.dirname(__file__)
    shutil.copytree(os.path.join(base, "spec-inspection"), tmp_path / "spec")
    shutil.copytree(os.path.join(base, "inspection-source"),
                    tmp_path / "source")
    config_file = tmp_path / "specitems.yml"
    config_file.write_text(_CONFIG.replace("tasks:", "other:"),
                           encoding="utf-8")
    argv = ["specupdatedigests", "--config-file", str(config_file)]
    status, log = _run(tmp_path, argv)
    assert status == 1
    assert "is invalid" in log
    config_file.write_text(_CONFIG, encoding="utf-8")
    status, log = _run(tmp_path, argv)
    assert status == 0
    assert "/check/scopes: recorded 4 digests" in log
    hashes = _scopes(tmp_path)
    assert all(digest is not None for digest in hashes)

    (tmp_path / "source" / "a.txt").write_text("beta\n", encoding="utf-8")
    status, log = _run(tmp_path, argv)
    assert status == 0
    assert "/check/scopes: recorded 0 digests" in log
    assert _scopes(tmp_path) == hashes

    status, log = _run(tmp_path, argv + ["/check/scopes"])
    assert status == 0
    assert "/check/scopes: recorded 1 digests" in log
    assert _scopes(tmp_path)[0] != hashes[0]
    assert _scopes(tmp_path)[1:] == hashes[1:]

    for uid in ("/check/none", "/nix"):
        status, log = _run(tmp_path, argv + [uid])
        assert status == 1
        assert f"{uid}: there is no item with inspection subject links" in log
