
import speech_recognition as sr
import string


class VoiceInput:

    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True

    def listen(self):

        try:
            with sr.Microphone() as source:

                print("\nManu AI: Listening...")

                self.recognizer.adjust_for_ambient_noise(
                    source,
                    duration=0.8
                )

                audio = self.recognizer.listen(
                    source,
                    timeout=5,
                    phrase_time_limit=10
                )

            print("Manu AI: Recognizing speech...")

            text = self.recognizer.recognize_google(audio)

            print("You:", text)

            return text

        except sr.WaitTimeoutError:
            print("Manu AI: No speech detected.")
            return None

        except sr.UnknownValueError:
            print("Manu AI: Sorry, I couldn't understand.")
            return None

        except sr.RequestError as error:
            print("Speech recognition error:", error)
            return None

        except OSError as error:
            print("Microphone error:", error)
            return None


if __name__ == "__main__":

    voice = VoiceInput()

    print("================================")
    print("       MANU AI VOICE TEST")
    print("================================")

    while True:

        try:
            result = voice.listen()

            if result:

                command = result.lower().strip()
                command = command.translate(
                    str.maketrans("", "", string.punctuation)
                )

                if command in ["exit", "stop", "quit"]:
                    print("Manu AI: Voice assistant stopped.")
                    break

        except KeyboardInterrupt:
            print("\nManu AI: Voice assistant stopped.")
            break
