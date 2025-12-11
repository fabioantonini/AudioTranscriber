# 📄 **Audio Transcription Tool (OpenAI Whisper & GPT-4o Transcribe Models)**

This script provides a simple command-line interface to transcribe audio files using OpenAI’s speech-to-text models, including:

* **`whisper-1`** (recommended for long audio files)
* **`gpt-4o-transcribe`**
* **`gpt-4o-mini-transcribe`**

It supports automatic language detection, forced language selection, optional output filenames, and optional trimming of the audio to a specified number of seconds.

---

# 🚀 Features

* Transcribe **any audio file** supported by ffmpeg (M4A, MP3, WAV, OGG, AAC, etc.)
* Optionally force the **language** (`--lang it`)
* Choose between different **OpenAI speech-to-text models** (`--model whisper-1`)
* Save the transcript to a user-defined output file (`--output file.txt`)
* **Trim the audio** before transcription (`--max-seconds N`)
* Automatic cleanup of temporary trimmed files
* Works on Windows, Linux, and macOS

---

# 📦 Requirements

### Python packages

Install dependencies:

```bash
pip install openai pydub
```

### ffmpeg (required only if you use `--max-seconds`)

To trim audio, pydub requires `ffmpeg` and `ffprobe` to be installed and available in your system PATH.

**Windows (recommended):**

```powershell
winget install Gyan.FFmpeg
```

**macOS (Homebrew):**

```bash
brew install ffmpeg
```

**Linux (Debian/Ubuntu):**

```bash
sudo apt install ffmpeg
```

Check installation:

```bash
ffmpeg -version
ffprobe -version
```

---

# 🔑 Environment Variable

Set your OpenAI API key:

### Linux / macOS:

```bash
export OPENAI_API_KEY="your_api_key_here"
```

### Windows PowerShell:

```powershell
$Env:OPENAI_API_KEY="your_api_key_here"
```

---

# 🧠 Supported Models

| Model Name                 | Notes                                                                |
| -------------------------- | -------------------------------------------------------------------- |
| **whisper-1**              | Best for long audio files (no duration limit, only file-size limit). |
| **gpt-4o-transcribe**      | Higher accuracy but stricter duration limits.                        |
| **gpt-4o-mini-transcribe** | Lightweight and cheap; max audio length ≈ 1400 seconds.              |

Use `--max-seconds` if the model rejects long audio input.

---

# ▶️ Usage

### **Basic transcription (auto-detect language)**

```bash
python whisper_transcriber.py audio.m4a
```

---

### **Force Italian transcription**

```bash
python whisper_transcriber.py audio.m4a --lang it
```

---

### **Specify output file**

```bash
python whisper_transcriber.py audio.m4a --output transcript.txt
```

---

### **Use GPT-4o mini transcribe + limit to first 500 seconds**

```bash
python whisper_transcriber.py audio.m4a \
    --lang it \
    --model gpt-4o-mini-transcribe \
    --max-seconds 500 \
    --output output_gpt4omini.txt
```

---

### **Recommended for long files: use Whisper-1**

```bash
python whisper_transcriber.py audio.m4a \
    --lang it \
    --model whisper-1 \
    --output full_transcript_whisper.txt
```

---

# 🛠 Optional Arguments Overview

| Flag                 | Description                                                                                 |
| -------------------- | ------------------------------------------------------------------------------------------- |
| `--lang it`          | Force transcription language (e.g., it, en, fr).                                            |
| `--model MODEL_NAME` | Choose OpenAI speech model. Default: `whisper-1`                                            |
| `--output file.txt`  | Save transcription to a custom file.                                                        |
| `--max-seconds N`    | Trim audio to first *N* seconds before transcription. Useful for models with strict limits. |

---

# ⚠️ Troubleshooting

### **Error: “audio duration is longer than 1400 seconds”**

You used `gpt-4o-mini-transcribe` or `gpt-4o-transcribe`.
Solution:

* switch to `whisper-1`, or
* add `--max-seconds 1390`

---

### **pydub error: “Couldn’t find ffmpeg / ffprobe”**

Install ffmpeg and ensure it is in your PATH.

Windows PowerShell:

```powershell
winget install Gyan.FFmpeg
```

---

### **Error: OPENAI_API_KEY not set**

Verify the environment variable:

```bash
echo $OPENAI_API_KEY
```

or PowerShell:

```powershell
echo $Env:OPENAI_API_KEY
```

---

# 📁 Example Transcript Output

After running the script, you will find a file like:

```
BPM_9Dic25_transcription.txt
```

containing the full transcription.

---

# 💬 Notes

This script is designed to be simple, reliable, and easy to extend.
If you want, it can be upgraded to:

* Output **SRT/VTT subtitle files**
* Process **entire folders** of audio
* Use **parallel transcription**
* Add a **progress bar**
* Provide a **Tkinter GUI**