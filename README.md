# Jarvis Master

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License: MIT](https://img.shields.io/badge/License-MIT-green)
![Voice Assistant](https://img.shields.io/badge/Type-Voice%20Assistant-orange)

A lightweight Python voice assistant inspired by the fictional Jarvis system. The project listens for a wake word, captures speech, and then responds with either:

- web page opening for common sites,
- music playback via predefined YouTube links,
- news headlines via the News API,
- or a conversational reply powered by OpenAI.

## Features

- Voice recognition using `SpeechRecognition`
- Text-to-speech playback using `gTTS` + `pygame`
- OpenAI chat completions for general assistant behavior
- Simple command routing for:
  - opening Google, Facebook, YouTube, LinkedIn
  - playing a predefined song from `musicLibrary.py`
  - fetching top news headlines
- Microphone diagnostics via `test_mic.py`

## Project Structure

- `main.py` – main voice assistant loop and command processing
- `client.py` – small OpenAI API example script
- `musicLibrary.py` – mapping of song names to YouTube links
- `test_mic.py` – microphone availability and live recognition test
- `requirements.txt` – Python dependencies

## Requirements

Python 3.8+ is recommended.

Install dependencies:

```bash
pip install -r requirements.txt
```

## Setup

1. Create and activate a virtual environment if you want an isolated setup.
2. Install the dependencies from `requirements.txt`.
3. Update the API placeholders in `main.py`:
   - `OPEN_AI_API_KEY`
   - `NEWS_API`
4. Ensure your microphone is working and available to the system.

## Running the Assistant

Start the main assistant:

```bash
python main.py
```

Once running:

- Say `jarvis`
- Wait for the assistant to respond
- Then speak a command such as:
  - `open google`
  - `open youtube`
  - `play stealth`
  - `news`

## Notes

- The assistant currently uses Google speech recognition through `recognize_google()`.
- `musicLibrary.py` contains a small number of sample song shortcuts.
- `client.py` is mainly a reference/example for using the OpenAI Python client directly.
- `test_mic.py` is useful for confirming microphone detection before using the assistant.

## Troubleshooting

If speech recognition fails:

- verify the microphone is connected and not muted,
- run `python test_mic.py` to inspect available devices,
- make sure the system microphone permissions are enabled.

If TTS or playback fails:

- confirm the `pygame` and audio dependencies are installed,
- check that your system audio output is configured correctly.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for the full text.

The MIT license permits reuse, modification, and distribution, provided that the copyright notice and permission notice are included in all copies or substantial portions of the software.

## Disclaimer

This project is a small personal assistant prototype and uses external API services for news and AI responses. You will need valid API credentials to use those features.
