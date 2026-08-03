# Create a Yvio SD card (macOS)

## Current findings

- ✅ The extracted installer source contains the card root structure `app.elf`, `menu/`, `osup/`, `pirates/`, and `system/`.
- ✅ The original card image is 507,379,712 bytes and uses an MBR partition table with an approximately 507 MB FAT16 partition.
- ✅ A manually prepared card used a 512 MB FAT16 partition named `NO NAME`; a full-size 4 GB FAT32 card was not recognized.
- ⚠️ The manually prepared FAT16 card is still not recognized by the console. Matching the broad filesystem layout is therefore necessary but may not be sufficient.

## Usage

1. Insert only the intended 4 GB SD card.
2. Run the executable script from the project directory:

   ```bash
   ./scripts/create_yvio_freibeuter_sd.py
   ```

3. The script shows removable physical media, including cards in a Mac's built-in SD reader. Verify the disk identifier, name, size, and connection. Press **Enter** to accept the entry marked `[Default]`.
4. Check the complete safety summary again. Press **Enter** once more to start formatting and copying, or enter `q` to cancel.

The whole disk can optionally be supplied directly (for example, `disk6`, not `disk6s1`):

   ```bash
   ./scripts/create_yvio_freibeuter_sd.py --disk /dev/disk6
   ```

The script rejects actual internal storage, non-removable media, and media substantially different from 4 GB. It rechecks the target immediately before erasing it, creates an MBR with one 512 MB FAT16 partition named `NO NAME`, and leaves the rest of the physical card unallocated. Finder therefore exposes only the approximately 512 MB volume, although Disk Utility will still correctly report the physical card as 4 GB. The script copies the contents of `freibeuter_extracted/` to the volume root, omits macOS metadata files, verifies every copied file with SHA-256, checks the volume, and ejects the card afterward.

The trailing free-space specification is essential on macOS. `diskutil` normally expands the last requested partition to fill the device, even if `512M` was supplied. The script therefore requests a 512 MB FAT16 partition followed by `Free Space` for the remainder. Without that second entry, the partition becomes approximately 4 GB and FAT16 formatting fails with error `-69850`.

The script deliberately copies file contents through plain byte streams rather than macOS's `fcopyfile` fast path. Testing showed that the fast path created AppleDouble `._*` files on FAT16, approximately doubling the entries in the large `pirates/sounds/de/` directory and causing orphan-cluster and “entries after end of directory” errors. Known AppleDouble, Spotlight, FSEvents, Finder, Trash, Time Machine, temporary-item, document-revision, volume-icon, and `.apdisk` metadata is removed from the newly formatted target. Because macOS can recreate metadata when a volume is mounted, cleanup runs again after the verification remount. The script confirms that only expected game files remain, unmounts the volume, runs an offline filesystem check through `diskutil verifyVolume`, and ejects the card without mounting it again. Using `diskutil` avoids the raw-device permission required by a direct `fsck_msdos /dev/rdisk…` invocation.

`diskutil partitionDisk` automatically mounts its newly created volume, allowing Spotlight to attach before the script regains control. The script immediately force-unmounts the still-empty partition to release `mdsync`, requests administrator authentication, and recreates FAT16 to erase everything written during that automatic mount. It then uses `mount_msdos` at a private temporary mount point under `/private/tmp`. This bypasses Disk Arbitration rather than relying on `nobrowse`, so Finder and Spotlight are not notified about the working volume.

On current macOS releases, both `nobrowse` and `sudo rm` can still be blocked from removing a protected `.Spotlight-V100` directory once Spotlight has created it. The script therefore prevents creation instead of depending on deletion. Administrator access is limited to formatting the exact validated partition and mounting that partition privately; source files are never modified.

The automatic first mount can be claimed immediately by the system `mdsync` process, which then vetoes a normal unmount. The script force-unmounts only the already validated target partition. The first forced unmount acts on an otherwise empty new volume; later forced unmounts occur only after `os.sync()` has flushed copied data and are followed by an offline read-only FAT check.

## Exact original reproduction

The available image size is confirmed, but the remaining compatibility difference is unknown. Items to investigate include the exact partition boundaries, FAT16 boot sector and geometry, cluster size, volume ID, directory-entry order, timestamps, hidden/system attributes, installer-side processing, and required Yvio OS version.
