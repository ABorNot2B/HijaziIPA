# Hijazi IPA Pad

A lightweight GUI for inserting IPA symbols, designed for dialect-sensitive transcription workflows in Hijazi Arabic and related varieties.

## Overview

This tool provides a grid-based interface for inserting IPA characters into any active application. It supports clipboard-based pasting and fallback typing, making it suitable for environments where direct input is restricted. The symbol set reflects phonological features common in Hijazi Arabic.

## Features

- Click-to-insert IPA symbols via clipboard or direct typing
- Includes consonants, vowels, diacritics, and length markers
- Hijazi-specific graphemes included (e.g.,`bˤ`, `wˤ`, `mˤ`, `zˤ`)
- Auto-hide during paste to avoid UI interference
- Always-on-top window -unless minimized- for efficient transcription
- Built with Tkinter for portability and minimal dependencies
- space button has been added for a mouse-only experience 😎

## Symbol Inventory

The pad includes the following IPA characters:
<pre>sˤ, dˤ, tˤ, ðˤ, bˤ, wˤ, mˤ, zˤ, ʕ, ħ, ɣ, b, d, g, k, q, t, ʔ, ɾ, x, h, f, θ, ð, s, z, ʃ, ʒ, m, n, ŋ, r, l, ɫ, j, w, a, i, u, ɑ, ɪ, ʊ, ɔ, ə, ʌ, e, o, ː, ̃, ̥, ̬, ̩, ̯, ʰ, ʲ, ˤ, ̝, ̞, SPACE
- 
</pre>

## Dependencies

Make sure the following is installed:

- Python 3.x
- tkinter (standard with most Python installations)
- pyperclip
- pyautogui


## Notes

- Optimized for Windows, hotkey behavior may vary on macOS/Linux.
- Font size and layout can be adjusted in the script for accessibility.

## Author

Developed by Abdullah Alharthi 

Part of an ongoing effort to support dialectal equity in computational linguistics.LicenseMIT License. Free to use, modify, and distribute with attribution.
