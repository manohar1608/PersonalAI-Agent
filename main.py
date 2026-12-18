
import threading
import re

from assistant.voice_input import VoiceInput
from assistant.voice_output import VoiceOutput
from assistant.brain import AIBrain


WAKE_WORD = "hey manu"


def main():

    print("=" * 45)
    print("       MANU AI PERSONAL ASSISTANT")
    print("=" * 45)

    try:
        brain = AIBrain()
        voice = VoiceInput()
        speaker = VoiceOutput()

    except Exception as error:
        print("Startup error:", error)
        return

    running = threading.Event()
    running.set()

    active = threading.Event()
    command_lock = threading.Lock()

    speaker.speak("Hello! Manu AI is ready.")

    print("\nManu AI is ready!")
    print("Say 'Hey Manu' to activate voice commands.")
    print("Type commands anytime.")
    print("Say 'Stop listening' to deactivate voice.")
    print("Say 'Exit' or press Ctrl+C to quit.")

    def process_command(command, source):

        command = re.sub(
            r"[^\w\s]",
            "",
            command.lower()
        ).strip()

        if not command:
            return

        with command_lock:

            if not running.is_set():
                return

            # Exit assistant
            if command in ["exit", "quit", "goodbye"]:
                running.clear()
                speaker.speak("Goodbye! Manu AI is shutting down.")
                return

            # Deactivate voice mode
            if command == "stop listening":
                active.clear()
                speaker.speak("Voice commands deactivated.")
                return

            # Wake word detection
            if source == "voice":

                if WAKE_WORD in command:

                    active.set()

                    remaining = command.split(
                        WAKE_WORD,
                        1
                    )[1].strip()

                    if not remaining:
                        speaker.speak("Yes, how can I help?")
                        return

                    command = remaining

                elif not active.is_set():
                    return

            print("\nManu AI is thinking...")

            answer = brain.ask(command)

            print("\nManu AI:", answer)

            speaker.speak(answer)

    # Continuous microphone listening
    def voice_loop():

        while running.is_set():

            try:

                command = voice.listen()

                if command and running.is_set():
                    process_command(command, "voice")

            except Exception as error:
                print("Voice error:", error)

    # Independent text input
    def text_loop():

        while running.is_set():

            try:

                command = input("\nYou (type command): ").strip()

                if command:
                    process_command(command, "text")

            except (EOFError, KeyboardInterrupt):
                running.clear()
                break

    voice_thread = threading.Thread(
        target=voice_loop,
        daemon=True
    )

    text_thread = threading.Thread(
        target=text_loop,
        daemon=True
    )

    voice_thread.start()
    text_thread.start()

    try:

        while running.is_set():
            running.wait(timeout=0.5)

    except KeyboardInterrupt:
        print("\nKeyboard interrupt received.")

    finally:
        running.clear()
        active.clear()
        print("\nManu AI session ended.")


if __name__ == "__main__":
    main()
