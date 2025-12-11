import os
import sys
import argparse
from openai import OpenAI
from pydub import AudioSegment


def parse_args():
    parser = argparse.ArgumentParser(
        description="Transcribe an audio file using OpenAI Whisper (API)."
    )

    parser.add_argument(
        "audio_path",
        help="Path to the audio file to transcribe (e.g., BPM_9Dic25.m4a)",
    )

    parser.add_argument(
        "--lang",
        "-l",
        dest="language",
        help="ISO 639-1 language code (e.g., it, en, fr). "
             "If omitted, Whisper will auto-detect the language.",
    )

    parser.add_argument(
        "--model",
        "-m",
        default="whisper-1",
        help='Whisper model to use (default: "whisper-1").',
    )

    parser.add_argument(
        "--output",
        "-o",
        dest="output_path",
        help="Optional output file path. If omitted, the script creates "
             "<audio_filename>_transcription.txt.",
    )

    parser.add_argument(
        "--max-seconds",
        type=int,
        dest="max_seconds",
        help="Limit transcription to the first N seconds of audio. "
             "If omitted, the full audio is used.",
    )

    return parser.parse_args()


def trim_audio(input_path, max_seconds):
    """
    Load an audio file with pydub and trim it to max_seconds.
    Returns the path of a temporary trimmed file.
    """
    print(f"Trimming audio to first {max_seconds} seconds...")

    audio = AudioSegment.from_file(input_path)
    trimmed = audio[: max_seconds * 1000]  # pydub works in milliseconds

    tmp_path = input_path + ".trimmed_tmp.wav"
    trimmed.export(tmp_path, format="wav")

    return tmp_path


def main():
    args = parse_args()

    # Load API key
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)

    audio_path = args.audio_path

    # File check
    if not os.path.isfile(audio_path):
        print(f"Error: audio file '{audio_path}' not found.")
        sys.exit(1)

    # Determine output path
    if args.output_path:
        out_path = args.output_path
    else:
        base, _ = os.path.splitext(audio_path)
        out_path = base + "_transcription.txt"

    # Trim audio if requested
    audio_to_transcribe = audio_path
    tmp_file = None

    if args.max_seconds:
        audio_to_transcribe = trim_audio(audio_path, args.max_seconds)
        tmp_file = audio_to_transcribe  # mark temp file for deletion

    # Initialize client
    client = OpenAI(api_key=api_key)

    print(f"Model: {args.model}")
    print(f"Audio file: {audio_path}")
    if args.language:
        print(f"Forced language: {args.language}")
    print(f"Output file: {out_path}")
    if args.max_seconds:
        print(f"Using only first {args.max_seconds} seconds of audio.")
    print("Starting transcription...\n")

    # Build request
    try:
        with open(audio_to_transcribe, "rb") as audio_file:
            request_kwargs = {
                "model": args.model,
                "file": audio_file,
            }
            if args.language:
                request_kwargs["language"] = args.language

            transcription = client.audio.transcriptions.create(**request_kwargs)

    except Exception as e:
        print("Error during transcription:")
        print(e)
        sys.exit(1)

    # Extract text
    text = getattr(transcription, "text", None) or str(transcription)

    print("--- TRANSCRIPTION OUTPUT ---\n")
    print(text)

    # Save text
    try:
        out_dir = os.path.dirname(out_path)
        if out_dir and not os.path.exists(out_dir):
            os.makedirs(out_dir, exist_ok=True)

        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"\nTranscription saved to: {out_path}")

    except Exception as e:
        print("Warning: could not save output file:")
        print(e)

    # Clean temp file
    if tmp_file and os.path.exists(tmp_file):
        os.remove(tmp_file)
        print(f"Temporary file removed: {tmp_file}")


if __name__ == "__main__":
    main()
