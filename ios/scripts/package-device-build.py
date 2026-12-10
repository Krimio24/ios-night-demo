#!/usr/bin/env python3
import argparse
import plistlib
import shutil
import subprocess
import tempfile
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--app", required=True, type=Path)
    parser.add_argument("--profile", required=True, type=Path)
    parser.add_argument("--identity", required=True)
    parser.add_argument("--team-id", required=True)
    parser.add_argument("--bundle-id", required=True)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    if not args.app.is_dir():
        raise SystemExit(f"Built app bundle does not exist: {args.app}")
    if not args.profile.is_file():
        raise SystemExit(f"Provisioning profile does not exist: {args.profile}")

    decoded_profile = subprocess.run(
        ["security", "cms", "-D", "-i", str(args.profile)],
        check=True,
        capture_output=True,
    ).stdout
    profile = plistlib.loads(decoded_profile)
    entitlements = profile.get("Entitlements")
    if not isinstance(entitlements, dict):
        raise SystemExit("Provisioning profile has no entitlements.")

    expected_app_id = args.team_id + "." + args.bundle_id
    if args.team_id not in profile.get("TeamIdentifier", []):
        raise SystemExit("Provisioning profile belongs to a different Apple team.")
    profile_app_id = entitlements.get("application-identifier", "")
    if profile_app_id.endswith(".*"):
        wildcard_prefix = profile_app_id[:-1]
        profile_app_id = (
            expected_app_id if expected_app_id.startswith(wildcard_prefix)
            else profile_app_id
        )
    if profile_app_id != expected_app_id:
        raise SystemExit(
            "Provisioning profile application identifier does not match "
            f"{expected_app_id}: {profile_app_id}"
        )
    entitlements["application-identifier"] = expected_app_id
    entitlements["com.apple.developer.team-identifier"] = args.team_id
    if "keychain-access-groups" in entitlements:
        groups = []
        for group in entitlements["keychain-access-groups"]:
            if group.endswith("*") and expected_app_id.startswith(group[:-1]):
                group = expected_app_id
            groups.append(group)
        entitlements["keychain-access-groups"] = groups

    with (args.app / "Info.plist").open("rb") as stream:
        app_info = plistlib.load(stream)
    if app_info.get("CFBundleIdentifier") != args.bundle_id:
        raise SystemExit("Built app bundle identifier does not match the requested ID.")
    shutil.copyfile(args.profile, args.app / "embedded.mobileprovision")
    with tempfile.TemporaryDirectory() as temporary:
        entitlements_path = Path(temporary) / "entitlements.plist"
        with entitlements_path.open("wb") as stream:
            plistlib.dump(entitlements, stream)

        subprocess.run(
            [
                "codesign", "--force", "--sign", args.identity,
                "--entitlements", str(entitlements_path),
                "--timestamp=none", "--generate-entitlement-der", str(args.app),
            ],
            check=True,
        )
        subprocess.run(
            ["codesign", "--verify", "--deep", "--strict", str(args.app)],
            check=True,
        )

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


if __name__ == "__main__":
    main()
