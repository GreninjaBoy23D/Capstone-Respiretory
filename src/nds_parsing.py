
import os
import json
import struct


class NDSAudioParser:

    def __init__(self, rom_path, output_dir=None):
        self.rom_path = rom_path

        if output_dir is None:
            output_dir = os.path.join(
                os.path.dirname(os.path.abspath(rom_path)),
                "extracted_audio"
            )

        self.output_dir = output_dir
        self.archive_dir = os.path.join(
            output_dir, "nds_archives"
        )

        self.archives = []

        os.makedirs(self.archive_dir, exist_ok=True)

    def find_sdat_archives(self, rom_data):
        """
        Locate SDAT archives using their file signatures.
        """

        position = 0

        while True:
            offset = rom_data.find(b"SDAT", position)

            if offset == -1:
                break

            position = offset + 4

            # SDAT header is 0x40 bytes.
            if offset + 0x40 > len(rom_data):
                continue

            try:
                byte_order, version, file_size, header_size, block_count = (
                    struct.unpack_from("<HHIHH", rom_data, offset + 4)
                )

                # Validate standard Nintendo DS SDAT header.
                if byte_order != 0xFEFF:
                    continue

                if header_size != 0x40:
                    continue

                if file_size < 0x40:
                    continue

                end_offset = offset + file_size

                if end_offset > len(rom_data):
                    continue

                archive_data = rom_data[offset:end_offset]

                self.archives.append({
                    "offset": offset,
                    "size": file_size,
                    "version": version,
                    "block_count": block_count,
                    "data": archive_data
                })

            except struct.error:
                continue

        return self.archives

    def parse_sdat_blocks(self, archive_data):
        """
        Read SDAT block information.
        """

        blocks = {}

        block_names = [
            "SYMB",
            "INFO",
            "FAT ",
            "FILE"
        ]

        for index, name in enumerate(block_names):

            entry_offset = 0x10 + (index * 8)

            try:
                block_offset, block_size = struct.unpack_from(
                    "<II", archive_data, entry_offset
                )

                if block_offset == 0:
                    continue

                if block_offset + block_size > len(archive_data):
                    continue

                block_magic = archive_data[
                    block_offset:block_offset + 4
                ]

                if block_magic != name.encode("ascii"):
                    continue

                blocks[name.strip()] = {
                    "offset": block_offset,
                    "size": block_size
                }

            except struct.error:
                continue

        return blocks

    def save_archives(self):
        """
        Save discovered SDAT archives to disk.
        """

        for index, archive in enumerate(
            self.archives, start=1
        ):

            filename = f"nds_audio_{index:03d}.sdat"

            output_path = os.path.join(
                self.archive_dir, filename
            )

            with open(output_path, "wb") as output_file:
                output_file.write(archive["data"])

            archive["filename"] = filename
            archive["output_path"] = output_path

            print(
                f"[Success] SDAT archive extracted: {filename}"
            )

    def parse(self):
        """
        Main Nintendo DS audio parsing function.
        """

        if not os.path.isfile(self.rom_path):
            raise FileNotFoundError(
                f"NDS ROM not found: {self.rom_path}"
            )

        print("\n=== Nintendo DS Audio Parser ===")

        with open(self.rom_path, "rb") as rom_file:
            rom_data = rom_file.read()

        print("[Info] Searching for SDAT archives...")

        self.find_sdat_archives(rom_data)

        if not self.archives:
            print(
                "[Warning] No valid SDAT archives were found."
            )
            print(
                "[Info] This game may use custom audio formats."
            )
            return []

        report = []

        for index, archive in enumerate(
            self.archives, start=1
        ):

            blocks = self.parse_sdat_blocks(
                archive["data"]
            )

            print(f"\nSDAT Archive #{index}")
            print(f"ROM Offset: {hex(archive['offset'])}")
            print(f"Archive Size: {archive['size']} bytes")
            print(f"Version: {archive['version']}")
            print(f"Block Count: {archive['block_count']}")

            print("\nDetected Blocks:")

            for block_name, details in blocks.items():
                print(
                    f"  {block_name}: "
                    f"Offset {hex(details['offset'])}, "
                    f"Size {details['size']} bytes"
                )

            report.append({
                "archive_number": index,
                "rom_offset": hex(archive["offset"]),
                "size": archive["size"],
                "version": archive["version"],
                "block_count": archive["block_count"],
                "blocks": blocks
            })

        self.save_archives()

        manifest_path = os.path.join(
            self.archive_dir,
            "nds_audio_manifest.json"
        )

        with open(manifest_path, "w", encoding="utf-8") as file:
            json.dump(report, file, indent=4)

        print("\n[Success] NDS audio analysis completed.")
        print(f"[Info] Audio manifest: {manifest_path}")

        return report
