from PySide6.QtWidgets import QApplication, QWidget, QLabel
from PySide6.QtCore import Qt, QPoint, QPropertyAnimation, QEasingCurve
from PySide6.QtGui import QPixmap, QShortcut, QKeySequence
import sys


class ShadowAvatar(QWidget):
    def __init__(self):
        super().__init__()

        self.click_through = False
        self.drag_position = QPoint()

        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint |
            Qt.Tool
        )

        self.setAttribute(Qt.WA_TranslucentBackground)

        # Avatar image
        self.label = QLabel(self)
        pixmap = QPixmap("avatar.png")

        # Resize avatar (controlled size)
        scaled = pixmap.scaledToHeight(320, Qt.SmoothTransformation)
        self.label.setPixmap(scaled)
        self.resize(scaled.width(), scaled.height())

        # Cyber glow effect via stylesheet
        self.setStyleSheet("""
            QWidget {
                background: transparent;
            }
        """)

        # Keyboard shortcuts
        self.toggle_shortcut = QShortcut(QKeySequence("Ctrl+Shift+S"), self)
        self.toggle_shortcut.activated.connect(self.toggle_click_through)

        self.exit_shortcut = QShortcut(QKeySequence("Ctrl+Shift+Q"), self)
        self.exit_shortcut.activated.connect(self.close)

    # -----------------------
    # Dragging
    # -----------------------

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_position = event.globalPosition().toPoint()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.LeftButton:
            delta = event.globalPosition().toPoint() - self.drag_position
            self.move(self.x() + delta.x(), self.y() + delta.y())
            self.drag_position = event.globalPosition().toPoint()

    def mouseReleaseEvent(self, event):
        self.snap_to_edge()

    # -----------------------
    # Snap to nearest edge
    # -----------------------

    def snap_to_edge(self):
        screen = QApplication.primaryScreen().availableGeometry()

        x = self.x()
        y = self.y()

        # Determine nearest horizontal edge
        if x + self.width() / 2 < screen.width() / 2:
            target_x = 0
        else:
            target_x = screen.width() - self.width()

        # Keep Y inside screen
        target_y = max(0, min(y, screen.height() - self.height()))

        # Animate movement
        self.animation = QPropertyAnimation(self, b"pos")
        self.animation.setDuration(200)
        self.animation.setEndValue(QPoint(target_x, target_y))
        self.animation.setEasingCurve(QEasingCurve.OutCubic)
        self.animation.start()

    # -----------------------
    # Toggle click-through
    # -----------------------

    def toggle_click_through(self):
        if self.click_through:
            self.setAttribute(Qt.WA_TransparentForMouseEvents, False)
            self.click_through = False
        else:
            self.setAttribute(Qt.WA_TransparentForMouseEvents, True)
            self.click_through = True


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ShadowAvatar()
    window.show()
    sys.exit(app.exec())
