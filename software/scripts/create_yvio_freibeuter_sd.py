#!/usr/bin/env python3
"""Create a Yvio "Freibeuter der Karibik" SD card on macOS.

The script interactively lists external media, lets the user confirm the target,
and validates it again immediately before erasing it.
"""

from __future__ import annotations

import argparse
import errno
import hashlib
import os
import plistlib
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SOURCE = PROJECT_ROOT / "freibeuter_extracted"
REQUIRED_PATHS = (
    "app.elf",
    "menu/de_menu.txt",
    "osup/OS.elf",
    "system/key_down.wav",
    "system/lowbatt.wav",
    "pirates/app.elf",
)
IGNORED_NAMES = {".DS_Store", "Thumbs.db"}
MACOS_METADATA_NAMES = {
    ".DS_Store",
    ".Spotlight-V100",
    ".fseventsd",
    ".Trashes",
    ".TemporaryItems",
    ".DocumentRevisions-V100",
    ".VolumeIcon.icns",
    ".metadata_never_index",
    ".metadata_never_index_unless_rootfs",
    ".com.apple.timemachine.donotpresent",
    ".com.apple.timemachine.supported",
    ".apdisk",
}
MIN_SIZE = 3_500_000_000
MAX_SIZE = 4_500_000_000


class CardError(RuntimeError):
    pass


def run(*args: str, capture: bool = False) -> subprocess.CompletedProcess[bytes]:
    try:
        return subprocess.run(
            args,
            check=True,
            stdout=subprocess.PIPE if capture else None,
            stderr=subprocess.PIPE if capture else None,
        )
    except FileNotFoundError as exc:
        raise CardError(f"Program not found: {args[0]}") from exc
    except subprocess.CalledProcessError as exc:
        detail = (exc.stderr or b"").decode("utf-8", "replace").strip()
        raise CardError(f"Command failed: {' '.join(args)}\n{detail}") from exc


def disk_info(identifier: str) -> dict:
    result = run("diskutil", "info", "-plist", identifier, capture=True)
    return plistlib.loads(result.stdout)


def is_whole_disk(info: dict) -> bool:
    """Handle the plist key used by different macOS releases."""
    return bool(info.get("Whole", info.get("WholeDisk", False)))


def disk_partitions(disk: str) -> list[dict]:
    result = run("diskutil", "list", "-plist", disk, capture=True)
    listing = plistlib.loads(result.stdout)
    target = disk.removeprefix("/dev/")
    for entry in listing.get("AllDisksAndPartitions", []):
        if entry.get("DeviceIdentifier") == target:
            return list(entry.get("Partitions", []))
    return []


def normalize_disk(value: str) -> str:
    name = value.removeprefix("/dev/")
    if not name.startswith("disk") or not name[4:].isdigit():
        raise CardError("The target must be a whole disk, e.g. /dev/disk6 (not disk6s1).")
    return f"/dev/{name}"


def candidate_disks() -> list[tuple[str, dict]]:
    """Return removable/ejectable whole physical media known to diskutil.

    A Mac's built-in SDXC reader is reported as Internal=True even though its
    inserted card is removable. Therefore discovery must not use diskutil's
    `external` filter.
    """
    result = run("diskutil", "list", "-plist", capture=True)
    listing = plistlib.loads(result.stdout)
    disks: list[tuple[str, dict]] = []
    for entry in listing.get("AllDisksAndPartitions", []):
        identifier = entry.get("DeviceIdentifier")
        if not identifier:
            continue
        disk = normalize_disk(str(identifier))
        try:
            info = disk_info(disk)
        except CardError:
            continue
        is_physical = str(info.get("VirtualOrPhysical", "Physical")).lower() == "physical"
        is_removable = info.get("Removable", False) or info.get("Ejectable", False)
        if is_whole_disk(info) and is_physical and is_removable:
            disks.append((disk, info))
    return disks


def choose_disk() -> str:
    disks = candidate_disks()
    if not disks:
        raise CardError(
            "No removable physical media found. Insert the SD card and run the script again."
        )

    # Put a removable 4-GB medium first so Enter selects the useful default,
    # while still showing every external disk for an informed choice.
    disks.sort(
        key=lambda item: not (
            item[1].get("Removable", False)
            and MIN_SIZE <= int(item[1].get("TotalSize", 0)) <= MAX_SIZE
        )
    )

    print("\nRemovable media:")
    for index, (disk, info) in enumerate(disks, 1):
        size = int(info.get("TotalSize", 0)) / 1_000_000_000
        default = "  [Default]" if index == 1 else ""
        print(
            f"  {index}) {disk}  {size:.2f} GB  "
            f"{info.get('MediaName', 'unknown')}  "
            f"({info.get('BusProtocol', 'unknown')}){default}"
        )

    while True:
        answer = input("\nSelect target [1]: ").strip()
        if not answer:
            return disks[0][0]
        if answer.lower() in {"q", "quit", "cancel"}:
            raise CardError("Cancelled by user.")
        if answer.isdigit() and 1 <= int(answer) <= len(disks):
            return disks[int(answer) - 1][0]
        print(f"Enter a number from 1 to {len(disks)} (or q to cancel).")


def validate_source(source: Path) -> None:
    if not source.is_dir():
        raise CardError(f"Source directory not found: {source}")
    missing = [item for item in REQUIRED_PATHS if not (source / item).is_file()]
    if missing:
        raise CardError("Incomplete game source; missing: " + ", ".join(missing))


def validate_target(disk: str) -> dict:
    info = disk_info(disk)
    if not is_whole_disk(info):
        raise CardError("The target is not a whole disk. Use e.g. /dev/disk6, not disk6s1.")
    if str(info.get("VirtualOrPhysical", "Physical")).lower() != "physical":
        raise CardError("The target must be physical media.")
    is_removable = info.get("Removable", False) or info.get("Ejectable", False)
    is_builtin_sd = (
        str(info.get("BusProtocol", "")).lower() == "secure digital"
        and is_removable
        and not info.get("OSInternalMedia", True)
    )
    if info.get("Internal", True) and not is_builtin_sd:
        raise CardError("Internal storage is never erased. Built-in removable SD media is allowed.")
    if not is_removable:
        raise CardError("macOS does not identify this medium as removable or ejectable.")
    size = int(info.get("TotalSize", 0))
    if not MIN_SIZE <= size <= MAX_SIZE:
        raise CardError(
            f"Wrong size: {size / 1_000_000_000:.2f} GB; expected a 4 GB card."
        )
    return info


def iter_source_files(source: Path):
    for path in sorted(source.rglob("*")):
        if path.is_file() and path.name not in IGNORED_NAMES and not path.name.startswith("._"):
            yield path, path.relative_to(source)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def copy_and_verify(source: Path, destination: Path) -> tuple[int, int]:
    files = list(iter_source_files(source))
    total = sum(path.stat().st_size for path, _ in files)
    copied = 0
    for index, (src, relative) in enumerate(files, 1):
        dst = destination / relative
        dst.parent.mkdir(parents=True, exist_ok=True)
        # Do not use shutil.copyfile on macOS here. Its fcopyfile fast path can
        # preserve extended metadata as AppleDouble `._*` files on FAT volumes.
        with src.open("rb") as input_stream, dst.open("wb") as output_stream:
            shutil.copyfileobj(input_stream, output_stream, length=1024 * 1024)
        copied += src.stat().st_size
        print(f"\rCopying  {index}/{len(files)}  {copied / max(total, 1):.0%}", end="", flush=True)
    print()
    for index, (src, relative) in enumerate(files, 1):
        dst = destination / relative
        if src.stat().st_size != dst.stat().st_size or sha256(src) != sha256(dst):
            raise CardError(f"Verification failed: {relative}")
        print(f"\rChecking {index}/{len(files)}", end="", flush=True)
    print()
    return len(files), total


def remove_macos_metadata(destination: Path) -> None:
    """Remove only known macOS metadata from the newly created target volume."""
    destination = destination.resolve()

    def remove_path(path: Path) -> None:
        # Every target must be an immediate child or descendant of the exact
        # mounted destination. Never pass an unresolved/broad path to sudo.
        resolved_parent = path.parent.resolve()
        if resolved_parent != destination and destination not in resolved_parent.parents:
            raise CardError(f"Refusing metadata cleanup outside target volume: {path}")
        try:
            if path.is_dir() and not path.is_symlink():
                shutil.rmtree(path)
            else:
                path.unlink(missing_ok=True)
        except OSError as exc:
            if exc.errno not in {errno.EPERM, errno.EACCES}:
                raise
            print(f"Administrator permission is required to remove {path.name}.")
            run("sudo", "-v")
            run("sudo", "rm", "-rf", "--", str(path))
        if path.exists():
            raise CardError(f"Could not remove macOS metadata: {path}")

    # Remove system-created trees first so recursive traversal never descends
    # into Spotlight databases or other irrelevant metadata.
    for name in MACOS_METADATA_NAMES:
        path = destination / name
        remove_path(path)
    for path in sorted(destination.rglob("*"), key=lambda item: len(item.parts), reverse=True):
        if path.name.startswith("._") or path.name in MACOS_METADATA_NAMES:
            remove_path(path)


def verify_destination_layout(source: Path, destination: Path) -> None:
    # FAT is case-insensitive and may expose short directory names in upper
    # case, so compare paths case-insensitively.
    expected = {relative.as_posix().casefold() for _, relative in iter_source_files(source)}
    actual = {
        path.relative_to(destination).as_posix().casefold()
        for path in destination.rglob("*")
        if path.is_file()
    }
    missing = sorted(expected - actual)
    extra = sorted(actual - expected)
    if missing or extra:
        details = []
        if missing:
            details.append("missing: " + ", ".join(missing[:10]))
        if extra:
            details.append("unexpected: " + ", ".join(extra[:10]))
        raise CardError("Target layout verification failed; " + "; ".join(details))


def mounted_partition_for(disk: str) -> tuple[str, Path]:
    partitions = disk_partitions(disk)
    if len(partitions) != 1:
        raise CardError("Exactly one partition was not found after formatting.")
    part_id = partitions[0].get("DeviceIdentifier")
    if not part_id:
        raise CardError("Partition identifier is missing.")
    for _ in range(10):
        part = disk_info(part_id)
        mount_point = part.get("MountPoint")
        if mount_point:
            return part_id, Path(mount_point)
        time.sleep(0.5)
    raise CardError("The new FAT16 partition was not mounted.")


def verify_fat16(partition: str) -> None:
    info = disk_info(partition)
    personality = str(info.get("FilesystemType", "") or info.get("FilesystemName", "")).lower()
    # diskutil's plist keys vary between macOS releases; textual info reliably
    # exposes the FAT subtype after mounting.
    text_info = run("diskutil", "info", partition, capture=True).stdout.decode("utf-8", "replace").lower()
    evidence = personality + "\n" + text_info
    if "fat16" not in evidence and "fat 16" not in evidence:
        raise CardError(
            "macOS did not identify the partition as FAT16. "
            "The card will not be written for safety."
        )


def make_private_mount_point() -> Path:
    return Path(tempfile.mkdtemp(prefix="yvio-card-", dir="/private/tmp"))


def mount_privately(partition: str, mount_point: Path) -> None:
    """Mount without Disk Arbitration so Finder/Spotlight are not notified."""
    device = "/dev/" + partition.removeprefix("/dev/")
    run(
        "sudo", "mount_msdos",
        "-o", "nobrowse,noatime",
        "-u", str(os.getuid()),
        "-g", str(os.getgid()),
        "-m", "755",
        device, str(mount_point),
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a 512 MB experimental Yvio FAT16 partition on a removable 4 GB SD card."
    )
    parser.add_argument(
        "--disk",
        help="Whole physical disk, e.g. /dev/disk6; omit for interactive selection",
    )
    parser.add_argument(
        "--source",
        type=Path,
        default=DEFAULT_SOURCE,
        help="Directory containing app.elf, menu/, osup/, pirates/, and system/",
    )
    parser.add_argument("--label", default="NO NAME", help='FAT16 volume name (default: "NO NAME")')
    parser.add_argument("--no-eject", action="store_true", help="Leave the card mounted after successful verification")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    disk = normalize_disk(args.disk) if args.disk else choose_disk()
    source = args.source.expanduser().resolve()
    validate_source(source)
    info = validate_target(disk)

    print("\nWARNING: The following medium will be completely erased:")
    print(f"  Device:     {disk}")
    print(f"  Name:       {info.get('MediaName', 'unknown')}")
    print(f"  Size:       {int(info.get('TotalSize', 0)) / 1_000_000_000:.2f} GB")
    print(f"  Connection: {info.get('BusProtocol', 'unknown')}")
    print(f"  Source:     {source}")
    print(f"  Format:     MBR + one 512 MB FAT16 partition named {args.label!r}")
    print("              Remaining card capacity will be left unallocated")
    print("\nVerify carefully: only the medium shown above will be erased.")
    answer = input(f"Type {disk} to erase the entire disk, or Enter to cancel: ").strip()
    if answer != disk:
        raise CardError("Cancelled. No disk was erased.")

    current = validate_target(disk)
    for key in ("DeviceIdentifier", "MediaName", "TotalSize", "BusProtocol", "DeviceTreePath", "MediaUUID"):
        if current.get(key) != info.get(key):
            raise CardError("Target changed after confirmation. No disk was erased.")
    print("\nFormatting card …")
    # diskutil normally expands the final partition to the end of the disk,
    # even when an exact size is supplied. A trailing Free Space triplet is
    # therefore required to keep the FAT16 partition at 512 MB.
    run(
        "diskutil", "partitionDisk", disk, "2", "MBRFormat",
        "MS-DOS FAT16", args.label, "512M",
        "Free Space", "unused", "R",
    )
    partitions = disk_partitions(disk)
    if len(partitions) != 1 or not partitions[0].get("DeviceIdentifier"):
        raise CardError("Could not determine the FAT16 target partition.")
    partition_id = partitions[0]["DeviceIdentifier"]

    # partitionDisk mounts the new volume automatically, which gives Spotlight
    # an opportunity to attach before this process regains control. Unmount it,
    # recreate FAT16 to erase anything macOS added, and mount directly without
    # Disk Arbitration so Finder and Spotlight are never notified.
    # mdsync can open the automatically mounted volume immediately and veto a
    # normal unmount. This volume is still empty, so forcing this exact
    # partition to unmount is safe here.
    run("diskutil", "unmount", "force", partition_id)
    print("Administrator permission is required for a private, Spotlight-free mount.")
    run("sudo", "-v")
    raw_partition = "/dev/r" + partition_id.removeprefix("/dev/")
    run("sudo", "newfs_msdos", "-F", "16", "-v", args.label, raw_partition)
    mount_point = make_private_mount_point()
    mount_privately(partition_id, mount_point)
    partition = partition_id
    verify_fat16(partition)
    print(f"Copying game files to {mount_point} …")
    count, total = copy_and_verify(source, mount_point)
    print("Removing macOS metadata …")
    remove_macos_metadata(mount_point)
    verify_destination_layout(source, mount_point)
    os.sync()

    # Force all cached FAT directory updates to disk before the offline check.
    run("diskutil", "unmount", "force", partition)
    mount_point.rmdir()
    # diskutil performs the offline fsck through the privileged system daemon;
    # invoking fsck_msdos on /dev/rdisk directly can be permission-denied.
    run("diskutil", "verifyVolume", partition)
    if not args.no_eject:
        run("diskutil", "eject", disk)
    else:
        mount_point = make_private_mount_point()
        mount_privately(partition, mount_point)
        verify_destination_layout(source, mount_point)
    print(f"\nDone: {count} files ({total / 1_000_000:.1f} MB) verified byte-for-byte.")
    print(
        "The SD card was ejected."
        if not args.no_eject
        else f"The SD card was checked offline and privately remounted at {mount_point}."
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (CardError, OSError, plistlib.InvalidFileException) as exc:
        print(f"\nERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
