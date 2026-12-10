#!/usr/bin/env python3
import argparse
from pathlib import Path


def replace_once(contents, old, new, description):
    count = contents.count(old)
    if count == 0 and new in contents:
        return contents
    if count != 1:
        raise SystemExit(
            f"Expected exactly one occurrence of {description}; found {count}."
        )
    return contents.replace(old, new, 1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--framework", required=True, type=Path)
    args = parser.parse_args()

    host = args.framework / "platforms" / "ios" / "NightIOSHost.swift"
    if not host.is_file():
        raise SystemExit(f"iOS framework host was not found: {host}")

    contents = host.read_text(encoding="utf-8")
    contents = replace_once(
        contents,
        "        config.assetsPak = assetPackPath\n",
        "        if let assetPackPath {\n"
        "            config.assetsPak = UnsafePointer(assetPackPath)\n"
        "        }\n",
        "the assetsPak pointer assignment",
    )
    contents = replace_once(
        contents,
        "link.add(to: .main, forMode: .common)",
        "link.add(to: .main, forMode: RunLoopMode.commonModes)",
        "the common run-loop mode",
    )
    host.write_text(contents, encoding="utf-8")
    print("Applied Swift SDK compatibility fixes to the temporary framework checkout.")


if __name__ == "__main__":
    main()
