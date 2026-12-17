# 🛡️ Mohammed Kaif's Cyber Security Terminal Wargame

A small, text-based Python game for curious future SREs and security enthusiasts. You're the on-call operator: choose the right port, unlock a terminal, and deal with a rogue process before the server goes down.

## 🎮 How to play

You'll need Python 3. There are no extra packages to install.

```bash
python3 mk_wargame.py
```

Answer each prompt in your terminal. Clear all three levels to win; a wrong answer ends the run, but you can always play again. Press Ctrl+C to leave at any time.

The scenarios are simplified puzzles, not a guide to operating a real server. In particular, changing an SSH port isn't a substitute for securing it, and a reversed string isn't encryption. Always investigate a real process before stopping it.

## 🧪 Run the tests

```bash
python3 -m unittest discover -s tests -v
```
