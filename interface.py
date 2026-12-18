
import sys
import html

from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QTextEdit,
    QLineEdit,
    QFrame,
    QSizePolicy,
)

from assistant.brain import AIBrain


class ManuAI(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Manu AI")
        self.resize(1200, 780)
        self.setMinimumSize(850, 600)

        # Connect existing AI brain
        self.brain = AIBrain()

        self.setStyleSheet("""
            QMainWindow {
                background-color: #212121;
            }

            QWidget {
                color: #ECECEC;
                font-family: Segoe UI;
                font-size: 14px;
            }

            QFrame#Sidebar {
                background-color: #171717;
                border: none;
            }

            QPushButton {
                background-color: transparent;
                color: #ECECEC;
                border: none;
                padding: 12px;
                text-align: left;
                border-radius: 8px;
            }

            QPushButton:hover {
                background-color: #303030;
            }

            QPushButton#SendButton {
                background-color: #FFFFFF;
                color: #171717;
                font-weight: bold;
                border-radius: 10px;
                padding: 10px 18px;
            }

            QPushButton#SendButton:hover {
                background-color: #D8D8D8;
            }

            QPushButton:disabled {
                color: #777777;
            }

            QLineEdit {
                background-color: #303030;
                border: 1px solid #454545;
                border-radius: 12px;
                padding: 14px;
                color: white;
            }

            QTextEdit {
                background-color: #212121;
                border: none;
                color: #ECECEC;
            }
        """)

        self.setup_ui()

    def setup_ui(self):

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # SIDEBAR
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(250)

        side_layout = QVBoxLayout(sidebar)
        side_layout.setContentsMargins(15, 20, 15, 20)

        logo = QLabel("✦  Manu AI")
        logo.setFont(QFont("Segoe UI", 20, QFont.Bold))
        side_layout.addWidget(logo)

        new_chat = QPushButton("+  New Chat")
        new_chat.clicked.connect(self.new_chat)
        side_layout.addWidget(new_chat)

        side_layout.addSpacing(25)

        history_title = QLabel("YOUR WORKSPACE")
        history_title.setStyleSheet(
            "color: #888888; font-size: 11px; font-weight: bold;"
        )
        side_layout.addWidget(history_title)

        self.history = QVBoxLayout()
        side_layout.addLayout(self.history)

        side_layout.addStretch()

        settings = QPushButton("⚙  Settings")
        settings.clicked.connect(self.show_settings)
        side_layout.addWidget(settings)

        profile = QLabel("●  Manu AI | Personal Assistant")
        profile.setStyleSheet("color: #999999; padding: 8px;")
        side_layout.addWidget(profile)

        # MAIN CHAT
        chat_area = QWidget()
        chat_layout = QVBoxLayout(chat_area)
        chat_layout.setContentsMargins(35, 20, 35, 20)
        chat_layout.setSpacing(15)

        header = QHBoxLayout()

        self.status = QLabel("Manu AI  ▾")
        self.status.setFont(QFont("Segoe UI", 15, QFont.Bold))

        header.addWidget(self.status)
        header.addStretch()

        voice_button = QPushButton("🎙  Voice")
        voice_button.clicked.connect(self.voice_message)
        header.addWidget(voice_button)

        chat_layout.addLayout(header)

        # CHAT MESSAGES
        self.messages = QTextEdit()
        self.messages.setReadOnly(True)
        self.messages.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )

        chat_layout.addWidget(self.messages)

        self.show_welcome()

        # MESSAGE INPUT
        input_frame = QFrame()
        input_layout = QHBoxLayout(input_frame)
        input_layout.setContentsMargins(0, 0, 0, 0)

        self.message_input = QLineEdit()
        self.message_input.setPlaceholderText("Message Manu AI...")
        self.message_input.returnPressed.connect(self.send_message)

        self.send_button = QPushButton("Send  ➤")
        self.send_button.setObjectName("SendButton")
        self.send_button.clicked.connect(self.send_message)

        input_layout.addWidget(self.message_input)
        input_layout.addWidget(self.send_button)

        chat_layout.addWidget(input_frame)

        footer = QLabel(
            "Manu AI can make mistakes. Verify important information."
        )
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("color: #777777; font-size: 11px;")

        chat_layout.addWidget(footer)

        main_layout.addWidget(sidebar)
        main_layout.addWidget(chat_area, 1)

    def show_welcome(self):

        self.messages.setHtml("""
            <div style="margin-top:130px; text-align:center;">
                <h1 style="color:#FFFFFF;">Hello, I'm Manu AI.</h1>
                <p style="color:#999999; font-size:16px;">
                    Your personal AI assistant.
                </p>
                <p style="color:#777777;">
                    Ask me anything or give me a command.
                </p>
            </div>
        """)

    def send_message(self):

        message = self.message_input.text().strip()

        if not message:
            return

        safe_message = html.escape(message)

        self.messages.append(
            f'<p style="color:#FFFFFF; margin-top:20px;">'
            f'<b>You</b><br>{safe_message}</p>'
        )

        self.message_input.clear()

        self.send_button.setEnabled(False)
        self.message_input.setEnabled(False)
        self.status.setText("Manu AI | Thinking...")

        QApplication.processEvents()

        try:

            answer = self.brain.ask(message)

            safe_answer = html.escape(str(answer))
            safe_answer = safe_answer.replace("\n", "<br>")

            self.messages.append(
                f'<p style="color:#AAAAAA; margin-top:15px;">'
                f'<b>Manu AI</b><br>{safe_answer}</p>'
            )

        except Exception as error:

            self.messages.append(
                f'<p style="color:#FF7777;">'
                f'<b>Error:</b> {html.escape(str(error))}</p>'
            )

        finally:

            self.send_button.setEnabled(True)
            self.message_input.setEnabled(True)
            self.status.setText("Manu AI  ▾")
            self.message_input.setFocus()

    def new_chat(self):

        self.messages.clear()

        # Reset conversation history
        self.brain = AIBrain()

        self.show_welcome()

    def voice_message(self):

        self.status.setText(
            "Manu AI | Voice integration coming next"
        )

    def show_settings(self):

        self.messages.append(
            '<p style="color:#AAAAAA;">'
            '<b>Settings</b><br>'
            'Voice and AI settings will be added next.'
            '</p>'
        )


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = ManuAI()
    window.show()

    sys.exit(app.exec())
