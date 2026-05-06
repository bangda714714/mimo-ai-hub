"""
Voice Demo
==========

Demonstrates text-to-speech and speech-to-text capabilities
using Xiaomi MiMo V2.5 audio models.

Usage:
    export MIMO_API_KEY="your-api-key"
    python examples/voice_demo.py
"""

from src import MiMoClient
from src.modules.voice import SpeechSynthesizer, SpeechRecognizer, VoiceAssistant


def main():
    client = MiMoClient()
    synthesizer = SpeechSynthesizer(client)
    recognizer = SpeechRecognizer(client)
    assistant = VoiceAssistant(client)

    # ---- Text-to-Speech ----
    print("=== Text-to-Speech ===")
    try:
        audio = synthesizer.synthesize(
            text="Hello! Welcome to MiMo AI Hub. I am powered by Xiaomi's large language model.",
            voice="default",
            speed=1.0,
            output_path="./output/hello.wav",
        )
        print(f"Audio generated: {len(audio)} bytes saved to ./output/hello.wav\n")
    except Exception as e:
        print(f"TTS requires MiMo API access. Error: {e}\n")

    # ---- List available voices ----
    print("=== Available Voices ===")
    voices = synthesizer.list_voices()
    print(f"Voices: {', '.join(voices)}\n")

    # ---- Speech-to-Text (requires audio file) ----
    print("=== Speech-to-Text ===")
    try:
        # Note: Replace with your own audio file path
        text = recognizer.transcribe("./output/hello.wav")
        print(f"Transcribed text: {text}\n")
    except Exception as e:
        print(f"STT requires a valid audio file. Error: {e}")
        print("Tip: First run TTS to generate an audio file, then transcribe it.\n")

    # ---- Full Voice Conversation Pipeline ----
    print("=== Voice Conversation Pipeline ===")
    print("This demonstrates: Speech -> Text -> AI -> Speech")
    print("Requires an input audio file to run completely.\n")

    client.close()


if __name__ == "__main__":
    main()
