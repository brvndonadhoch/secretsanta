# 🎅 Secret Santa Generator

A lightweight, terminal-based Python application designed to perfectly automate Secret Santa gift exchanges. This tool ensures an optimal, continuous matching loop where every participant gets to give and receive exactly one gift, with zero risk of self-gifting or broken chains.

## ✨ Features

* **Perfect Loop Logic**: Uses a circular chain algorithm so that the pairing flows seamlessly from one person to the next, ending back at the first person.
* **Zero Self-Matching**: Guarantees that no participant will ever draw their own name.
* **Robust Input Validation**: Actively prevents application crashes by catching non-integer inputs and enforcing a minimum rule of at least 3 participants.
* **No Even-Number Restriction**: Unlike basic pairing systems, this circular chain architecture works flawlessly with both odd and even numbers of players.
* **Standard Python Structure**: Well-organized code leveraging clean function scoping (`def main()`) and entry-point blocks (`if __name__ == "__main__":`).

## 🚀 How It Works

1. Run the script in your terminal.
2. Enter the total number of participants.
3. Type in the name of each participant when prompted.
4. The application copies and shuffles the list safely, matching each person with a unique recipient.
