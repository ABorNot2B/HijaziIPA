import tkinter as tk
import pyperclip
import pyautogui
import threading
import time

# IPA symbols (ɒ, æ removed; bˤ, wˤ, mˤ, zˤ added)
symbols = [
    'sˤ', 'dˤ', 'tˤ', 'ðˤ', 'bˤ', 'wˤ', 'mˤ', 'zˤ',
    'ʕ', 'ħ', 'ɣ', 'b', 'd', 'g', 'k', 'q', 't', 'ʔ', 'ɾ', 'x', 'h',
    'f', 'θ', 'ð', 's', 'z', 'ʃ', 'ʒ',
    'm', 'n', 'ŋ', 'r', 'l', 'ɫ', 'j', 'w',
    'a', 'i', 'u', 'ɑ', 'ɪ', 'ʊ', 'ɔ', 'ə', 'ʌ', 'e', 'o',
    'ː', '̃', '̥', '̬', '̩', '̯', 'ʰ', 'ʲ', 'ˤ', '̝', '̞', ' '
]

def stealth_paste(symbol):
    def do_paste():
        root.withdraw()
        time.sleep(0.2)
        try:
            pyperclip.copy(symbol)
            time.sleep(0.05)
            pyautogui.hotkey('ctrl', 'v')
        except Exception:
            pyautogui.write(symbol)
        time.sleep(0.1)
        root.deiconify()

    threading.Thread(target=do_paste).start()

root = tk.Tk()
root.title("Hijazi IPA Pad")
root.geometry("520x400")
root.attributes('-topmost', True)

for i, sym in enumerate(symbols):
    label = sym if sym != ' ' else 'SPACE'
    btn = tk.Button(root, text=label, width=5, height=2,
                    font=('Arial', 14),
                    command=lambda s=sym: stealth_paste(s))
    btn.grid(row=i // 8, column=i % 8, padx=4, pady=4)

root.mainloop()