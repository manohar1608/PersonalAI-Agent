
import pyttsx3


class VoiceOutput:
    def __init__(self):
        self.engine = pyttsx3.init()

        self.engine.setProperty("rate", 175)
        self.engine.setProperty("volume", 1.0)

    def speak(self, text):
        """Convert text into spoken audio."""

        print(f"Assistant: {text}")

        self.engine.say(text)
        self.engine.runAndWait()


if __name__ == "__main__":
    speaker = VoiceOutput()
    speaker.speak(
        "Hello! I am your personal AI assistant. "
        "My voice engine is working successfully."
    )
