"""Verify the approved terms and ownership notices on tracked model files."""

import hashlib
import subprocess
import sys
from pathlib import Path

LICENSES = {'LICENSE.txt': '4ba92ae3ce5f71c40c40d5ed0b6f14311e264c2208fdfd5c4d8d17998f247de3',
 'MESHES-LICENSE': '20703fe02c4d12e1541bc465a8851ebfab56d3c8496b3576246356af8a427863'}
HEADERS = {'.obj': b'# (c) 2025-2026 Proception Inc. All rights reserved.\n# Proprieta'
         b'ry ProHand geometry. See MESHES-LICENSE.\n# External use requires'
         b' written project permission from Proception Inc.\n# Do not redist'
         b'ribute or reverse engineer. AI use needs separate written approv'
         b'al.\n# Report your project and intended use to contact@proception'
         b'.ai.\n',
 '.stl': b'(c) Proception Inc. Written permission required. See MESHES-LICENSE.'
         b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00',
 '.urdf': b'<!--\n(c) 2025-2026 Proception Inc. All rights reserved.\nBSD 3-Cl'
          b'ause License. See LICENSE.txt.\nFor any embedded geometry only:\nP'
          b'roprietary ProHand geometry. See MESHES-LICENSE.\nExternal use re'
          b'quires written project permission from Proception Inc.\nDo not re'
          b'distribute or reverse engineer. AI use needs separate written ap'
          b'proval.\nReport your project and intended use to contact@procepti'
          b'on.ai.\n-->\n',
 '.usda': b'#usda 1.0\n# (c) 2025-2026 Proception Inc. All rights reserved.\n#'
          b' Proprietary ProHand geometry. See MESHES-LICENSE.\n# External us'
          b'e requires written project permission from Proception Inc.\n# Do '
          b'not redistribute or reverse engineer. AI use needs separate writ'
          b'ten approval.\n# Report your project and intended use to contact@'
          b'proception.ai.\n',
 '.xml': b'<!--\n(c) 2025-2026 Proception Inc. All rights reserved.\nBSD 3-Cl'
         b'ause License. See LICENSE.txt.\nFor any embedded geometry only:\nP'
         b'roprietary ProHand geometry. See MESHES-LICENSE.\nExternal use re'
         b'quires written project permission from Proception Inc.\nDo not re'
         b'distribute or reverse engineer. AI use needs separate written approv'
         b'al.\nReport your project and intended use to contact@proception.a'
         b'i.\n-->\n'}


def main():
    errors = []
    for name, digest in LICENSES.items():
        if hashlib.sha256(Path(name).read_bytes()).hexdigest() != digest:
            errors.append(f"{name}: license text changed")
    files = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    for name in filter(None, files):
        path = Path(name)
        kind = path.suffix.lower()
        if kind not in HEADERS:
            continue
        if path.is_symlink():
            errors.append(f"{name}: expected a regular file")
            continue
        with path.open("rb") as stream:
            header = stream.read(2048)
        if kind in {".xml", ".urdf"} and header.startswith(b"<?xml"):
            header = header.partition(b"?>")[2].lstrip()
        if not header.startswith(HEADERS[kind]):
            errors.append(f"{name}: missing or stale model notice")
    if errors:
        sys.exit("\n".join(errors))
    print("Model notices verified")


if __name__ == "__main__":
    main()
