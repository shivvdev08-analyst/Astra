from pathlib import Path
import subprocess
import tempfile
import winsound


class TextToSpeech:
    def __init__(self):
        self.project_root = Path(__file__).resolve().parents[2]

        self.piper_exe = self.project_root / "models" / "piper" / "piper.exe"
        self.voice_model = (
            self.project_root / "app" / "voice" / "en_US-lessac-medium.onnx"
        )

    def speak(self, text: str):
        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp:
                wav_file = temp.name

            command = [
                str(self.piper_exe),
                "--model",
                str(self.voice_model),
                "--output_file",
                wav_file,
            ]

            subprocess.run(
                command,
                input=text,
                text=True,
                check=True,
            )

            winsound.PlaySound(wav_file, winsound.SND_FILENAME)

        except Exception as e:
            print(f"[TTS ERROR] {e}")