#!/usr/bin/env python3
import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--app", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    if not args.app.is_dir():
        raise SystemExit(f"Built app bundle does not exist: {args.app}")
    if args.app.suffix != ".app":
        raise SystemExit(f"Expected an .app bundle: {args.app}")

    with tempfile.TemporaryDirectory() as temporary:
        payload = Path(temporary) / "Payload"
        payload.mkdir()
        shutil.copytree(args.app, payload / args.app.name, symlinks=True)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [
                "ditto", "-c", "-k", "--sequesterRsrc", "--keepParent",
                str(payload), str(args.output),
            ],
            check=True,
        )

    print(f"Packaged unsigned IPA: {args.output}")


if __name__ == "__main__":
    main()
