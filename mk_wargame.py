"""A small, terminal-based security wargame."""


def read_number(prompt):
    """Keep asking until the player enters a whole number."""
    while True:
        answer = input(prompt).strip()
        try:
            return int(answer)
        except ValueError:
            print("Please enter a whole number (for example, 22).")


def play_level_1():
    print("\n=========================================")
    print("★ LEVEL 1: THE PORT SENTRY ★")
    print("=========================================")
    print("SYSTEM ALERT: You need to open a remote shell on the server.")
    print("Which standard port is normally used for SSH?")
    print("Available ports: [80, 443, 8080, 22, 2220]")

    choice = read_number("Enter target port number: ")
    if choice == 22:
        print("[PASS] Port 22 is the standard SSH port. Tunnel open!")
        return True
    if choice == 2220:
        print("[FAIL] SSH can use a custom port, but 2220 isn't its standard port.")
        print("Changing the port alone doesn't secure SSH.")
    elif choice == 443:
        print("[FAIL] Port 443 normally serves HTTPS, not SSH.")
    elif choice in (80, 8080):
        print("[FAIL] Those ports are commonly used for HTTP, not SSH.")
    else:
        print("[FAIL] That's not the standard SSH port.")
    return False


def play_level_2():
    print("\n=========================================")
    print("★ LEVEL 2: THE TERMINAL LOCK ★")
    print("=========================================")
    scrambled_key = "--sIs_ERS_rUM--"
    print(f"SYSTEM ALERT: The terminal is locked! Scrambled key: {scrambled_key}")
    print("Hint: the key has been written backwards. Read it from right to left.")
    print("This is a puzzle, not real encryption. Case matters!")

    guess = input("Enter the unscrambled password: ").strip()
    if guess == scrambled_key[::-1]:
        print("[PASS] Key accepted. Access granted!")
        return True
    print("[FAIL] That key didn't unlock the terminal.")
    return False


def play_level_3():
    print("\n=========================================")
    print("★ LEVEL 3: THE ROGUE PROCESS ★")
    print("=========================================")
    print("A confirmed malicious process is unresponsive to a graceful stop.")
    print("Find its PID and choose the signal that forces it to stop.")
    print("-------------------------------------------")
    print("|PROCESS NAME|    PID     |   CPU USAGE   |")
    print("-------------------------------------------")
    print("|  systemd   |     1      |      0.0%     |")
    print("|  nginx     |    1204    |      1.5%     |")
    print("|  postgres  |    2405    |      0.8%     |")
    print("|  xmrig_mine|    9945    |      99.9%    |")
    print("-------------------------------------------")
    print("Signals: 15 = SIGTERM (graceful), 9 = SIGKILL (forced)")

    target_pid = read_number("Enter PID of the rogue process: ")
    kill_signal = read_number("Enter signal number: ")
    if target_pid == 9945 and kill_signal == 9:
        print("[PASS] SIGKILL sent to the rogue process. Server saved!")
        print("In real life, investigate first and try a graceful stop when possible.")
        return True
    print("[FAIL] Incorrect target or signal. The server is still in trouble.")
    return False


def run_game():
    print("\n=========================================================")
    print("★ KAIF'S CYBER SECURITY WARGAME ★")
    print("=========================================================\n")
    print("Welcome, SRE Operator. Your mission is to protect the infrastructure.")
    print("Clear all three levels to stop the intrusion.\n")

    levels = (
        (play_level_1, "Security breach detected. Infrastructure compromised."),
        (play_level_2, "Terminal locked. The response team can't get in."),
        (play_level_3, "The rogue process is still running. Server overloaded."),
    )
    for play_level, failure_message in levels:
        if not play_level():
            print(f"\n[GAME OVER] {failure_message}")
            return False

    print("\n=========================================================")
    print("★ CONGRATULATIONS, OPERATOR! ★")
    print("YOU HAVE SUCCESSFULLY SECURED THE INFRASTRUCTURE!")
    print("=========================================================")
    return True


def main():
    try:
        while True:
            run_game()
            while True:
                answer = input("\nPlay again? [y/n]: ").strip().lower()
                if answer in ("y", "yes"):
                    break
                if answer in ("n", "no"):
                    print("Thanks for playing. Stay curious!")
                    return
                print("Please enter y or n.")
    except (EOFError, KeyboardInterrupt):
        print("\n\nSigning off. Thanks for playing!")


if __name__ == "__main__":
    main()
