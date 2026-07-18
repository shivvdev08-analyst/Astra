import tempfile

import numpy as np
import sounddevice as sd
import scipy.io.wavfile as wav

from faster_whisper import WhisperModel


class SpeechToText:
    def __init__(self):
        print("Loading Whisper model...")
        self.model = WhisperModel(
            "base",
            device="cpu",
            compute_type="int8"
        )
        print("Whisper model loaded.")

    def listen(self, duration=5, sample_rate=16000):
        print(f"Listening for {duration} seconds...")

        audio = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=1,
            dtype=np.int16
        )

        sd.wait()

        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp_file:
            wav.write(temp_file.name, sample_rate, audio)

            segments, _ = self.model.transcribe(
            temp_file.name,
            language="en")

        text = " ".join(segment.text for segment in segments)

        return text.strip()