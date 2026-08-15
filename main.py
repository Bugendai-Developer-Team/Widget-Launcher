"""
Widget Launcher - başlangıç noktası.

Çalıştırmak için:  python main.py
"""

import tkinter as tk
from core.loader import scan_widgets


def main():
    root = tk.Tk()
    root.withdraw()  # ana pencereyi gizle, sadece widget'lar görünsün

    widgets = scan_widgets()
    print(f"{len(widgets)} widget bulundu.")

    for widget in widgets:
        widget.create_window(root)

    # TODO (ekip): sistem tepsisi ikonu ekleyin (örn. pystray ile).
    # Kapatma / "yeniden tara" gibi komutlar oradan tetiklenebilir.
    # Şu an programı kapatmak için Ctrl+C (terminalden) gerekiyor.

    root.mainloop()


if __name__ == "__main__":
    main()
