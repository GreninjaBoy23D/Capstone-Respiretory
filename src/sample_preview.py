
import os


def preview_samples(sample_dir):
    """
    Display extracted WAV samples and allow the user
    to preview a selected sample using Windows Media Player.
    """

    if not os.path.isdir(sample_dir):
        print("[Error] Extracted audio directory not found.")
        return

    # Find all extracted WAV files.
    wav_files = [
        file for file in os.listdir(sample_dir)
        if file.lower().endswith(".wav")
    ]

    if not wav_files:
        print("[Warning] No WAV samples available to preview.")
        return

    print("\n=== Extracted Audio Samples ===")

    for index, filename in enumerate(wav_files, start=1):
        print(f"{index}. {filename}")

    print("\n0. Skip audio preview")

    while True:
        choice = input(
            "\nEnter the number of the sample to preview: "
        ).strip()

        if choice == "0":
            print("[Info] Audio preview skipped.")
            return

        if not choice.isdigit():
            print("[Error] Please enter a valid number.")
            continue

        selection = int(choice)

        if 1 <= selection <= len(wav_files):

            selected_file = wav_files[selection - 1]

            sample_path = os.path.abspath(
                os.path.join(sample_dir, selected_file)
            )

            try:
                print(f"\n[Info] Opening sample: {selected_file}")

                # Open WAV file using Windows default media player.
                os.startfile(sample_path)

                print("[Success] Audio sample opened.")

            except OSError as error:
                print(f"[Error] Unable to open audio: {error}")

            return

        else:
            print("[Error] Selection is outside the available range.")
