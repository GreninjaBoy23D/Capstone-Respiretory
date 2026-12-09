
import os
import re


def rename_samples(sample_dir):
    """
    Allow users to rename extracted WAV samples.
    """

    if not os.path.isdir(sample_dir):
        print("[Error] Extracted audio directory not found.")
        return

    wav_files = [
        file for file in os.listdir(sample_dir)
        if file.lower().endswith(".wav")
    ]

    if not wav_files:
        print("[Warning] No extracted WAV samples found.")
        return

    print("\n=== Rename Extracted Samples ===")

    while True:

        # Refresh sample list after each rename.
        wav_files = sorted([
            file for file in os.listdir(sample_dir)
            if file.lower().endswith(".wav")
        ])

        if not wav_files:
            print("[Warning] No WAV samples remain.")
            return

        print("\nAvailable Samples:")

        for index, filename in enumerate(wav_files, start=1):
            print(f"{index}. {filename}")

        print("\n0. Finish renaming")

        choice = input(
            "\nSelect a sample to rename: "
        ).strip()

        if choice == "0":
            print("[Info] Sample renaming completed.")
            return

        if not choice.isdigit():
            print("[Error] Enter a valid number.")
            continue

        selection = int(choice)

        if selection < 1 or selection > len(wav_files):
            print("[Error] Invalid sample selection.")
            continue

        old_name = wav_files[selection - 1]
        old_path = os.path.join(sample_dir, old_name)

        new_name = input(
            "Enter the new sample name (without .wav): "
        ).strip()

        # Remove an optional WAV extension.
        if new_name.lower().endswith(".wav"):
            new_name = new_name[:-4]

        # Replace characters that are invalid in filenames.
        new_name = re.sub(r'[<>:"/\\|?*]', "_", new_name)

        if not new_name:
            print("[Error] Sample name cannot be empty.")
            continue

        new_filename = new_name + ".wav"
        new_path = os.path.join(sample_dir, new_filename)

        if os.path.exists(new_path):
            print("[Error] A sample with that name already exists.")
            continue

        try:
            os.rename(old_path, new_path)

            print(
                f"[Success] Renamed '{old_name}' "
                f"to '{new_filename}'."
            )

        except OSError as error:
            print(f"[Error] Unable to rename sample: {error}")
