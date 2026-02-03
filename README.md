# LazyVidAI

A simple, streamlined video summarization tool that uses OpenAI's **Whisper** for transcription and Facebook's **BART** for summarization. Users can upload video files to get concise summaries or full transcripts with customizable detail levels.

## Features

- **Dual Mode:** Generate a "Summary", "Full Transcript", or both.
- **Smart Chunking:** Automatically splits long videos into manageable pieces to prevent AI memory errors.
- **Customizable Detail:** Choose between Short, Medium, or Long summaries.
- **Downloadable Results:** Export your findings to text files.

## Prerequisites

### 1. System Tools (FFmpeg)

This app requires **FFmpeg** installed on your system to process video files.

- **Mac:** `brew install ffmpeg`
- **Windows:** [Download FFmpeg](https://ffmpeg.org/download.html) and add it to your System PATH.
- **Ubuntu/Debian:** `sudo apt install ffmpeg`

### 2. Python Environment

It is recommended to use Conda or venv.

```bash
conda create -n video_summarizer python=3.9
conda activate video_summarizer
```

## Installation

### 1. Install PyTorch (CPU Optimized)

**Note:** If you have a dedicated NVIDIA GPU, you can skip this to install the standard version in the next step.

To keep the installation light (CPU only), run this before installing requirements:

```bash
pip install torch torchaudio --index-url [https://download.pytorch.org/whl/cpu](https://download.pytorch.org/whl/cpu)
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### 1. Start the App

```bash
streamlit run app.py
```

### 2. Upload & Analyze

Open the URL provided in the terminal (usually http://localhost:8501).

Upload a video file (.mp4, .mov, .avi).

Adjust settings in the sidebar (Summary Length, Model Size).

Click Analyze Video.

## Project Structure

app.py: The Streamlit frontend and UI logic.

main.py: The orchestration pipeline connecting the UI to the backend logic.

transcriber.py: Handles audio extraction (FFmpeg) and transcription (Whisper).

summarizer.py: Handles text summarization (HuggingFace Transformers).

utils.py: Helper functions for text chunking.
