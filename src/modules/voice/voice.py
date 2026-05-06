"""Voice synthesis (TTS) and recognition (STT) using MiMo models."""

from pathlib import Path
from loguru import logger
from src.core.client import MiMoClient


class SpeechSynthesizer:
    """
    Convert text to natural-sounding speech using MiMo TTS.
    
    Supports multiple voices and speed control.
    """

    def __init__(self, client: MiMoClient, model: str = "mimo-v2.5-tts"):
        self.client = client
        self.model = model

    def synthesize(
        self,
        text: str,
        voice: str = "default",
        speed: float = 1.0,
        output_path: str | None = None,
    ) -> bytes:
        """
        Convert text to speech.
        
        Args:
            text: Text to convert to speech.
            voice: Voice selection (e.g., "default", "female_1", "male_1").
            speed: Speech speed (0.5 to 2.0).
            output_path: Optional path to save the audio file.
            
        Returns:
            Audio bytes (WAV format).
        """
        audio_bytes = self.client.voice.text_to_speech(
            text=text,
            voice=voice,
            speed=speed,
            model=self.model,
        )

        if output_path:
            output = Path(output_path)
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(audio_bytes)
            logger.info(f"Audio saved: {output}")

        return audio_bytes

    def list_voices(self) -> list[str]:
        """List available voice options."""
        return ["default", "female_1", "female_2", "male_1", "male_2", "child_1", "narration"]


class SpeechRecognizer:
    """
    Transcribe speech to text using MiMo Whisper model.
    
    Supports various audio formats.
    """

    def __init__(self, client: MiMoClient, model: str = "mimo-v2.5-whisper"):
        self.client = client
        self.model = model

    def transcribe(self, audio_path: str, language: str | None = None) -> str:
        """
        Transcribe an audio file to text.
        
        Args:
            audio_path: Path to the audio file.
            language: Optional language code (e.g., "zh", "en").
            
        Returns:
            Transcribed text.
        """
        text = self.client.voice.speech_to_text(
            audio_file_path=audio_path,
            model=self.model,
        )
        return text

    def transcribe_file(self, audio_path: str, output_path: str | None = None) -> str:
        """
        Transcribe audio and optionally save to a text file.
        """
        text = self.transcribe(audio_path)

        if output_path:
            output = Path(output_path)
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(text, encoding="utf-8")
            logger.info(f"Transcription saved: {output}")

        return text


class VoiceAssistant:
    """
    Full voice interaction assistant combining TTS, chat, and STT.
    
    Supports voice input → AI processing → voice output pipeline.
    """

    def __init__(
        self,
        client: MiMoClient,
        tts_model: str = "mimo-v2.5-tts",
        stt_model: str = "mimo-v2.5-whisper",
        chat_model: str = "mimo-v2.5-reasoning",
    ):
        self.client = client
        self.synthesizer = SpeechSynthesizer(client, tts_model)
        self.recognizer = SpeechRecognizer(client, stt_model)
        self.chat_model = chat_model

    def voice_conversation(
        self,
        audio_input_path: str,
        voice: str = "default",
        output_audio_path: str | None = None,
    ) -> tuple[str, bytes]:
        """
        Complete voice conversation pipeline:
        Speech → Text → AI Response → Speech
        
        Args:
            audio_input_path: Path to input audio file.
            voice: Voice for response synthesis.
            output_audio_path: Optional path to save response audio.
            
        Returns:
            Tuple of (response_text, response_audio_bytes).
        """
        # Step 1: Speech to Text
        logger.info("Transcribing audio input...")
        user_text = self.recognizer.transcribe(audio_input_path)
        logger.info(f"User said: {user_text}")

        # Step 2: AI Processing
        logger.info("Generating AI response...")
        response = self.client.chat.complete(
            messages=[{"role": "user", "content": user_text}],
            model=self.chat_model,
        )
        ai_text = response.text
        logger.info(f"AI response: {ai_text}")

        # Step 3: Text to Speech
        logger.info("Synthesizing speech output...")
        audio_bytes = self.synthesizer.synthesize(
            text=ai_text,
            voice=voice,
            output_path=output_audio_path,
        )

        return ai_text, audio_bytes
