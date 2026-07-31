import os

# ========================================================
# ★ MODULE 1: THE PORT SENTRY
# ========================================================
def play_level_1():
    print("\n=========================================")
    print("★ LEVEL 1: THE PORT SENTRY ★")
    print("=========================================")
    print("SYSTEM ALERT: An intruder is sniffing our network packets!")
    print("Available ports to route traffic: [80, 443, 8080, 22, 2220]")
    
    choice = int(input("Enter target port number: "))
    
    if choice == 22:
        print("[PASS] Standard SSH port selected. Tunnel open.")
        return True
    elif choice == 2220:
        print("[PASS] Elite non-standard port selected! Hacker bypassed.")
        return True
    elif choice == 80 or choice == 8080:
        print("[FAIL] Outage! Unencrypted HTTP port used. Hacker stole credentials!")
        return False
    else:
        print("[FAIL] Wrong port. Connection timed out or blocked.")
        return False

# ========================================================
# ★ MODULE 2: THE CRYPTOGRAPHIC DECRYPTER
# ========================================================
def play_level_2():
    print("\n=========================================")
    print("★ LEVEL 2: THE CRYPTOGRAPHIC DECRYPTER ★")
    print("=========================================")
    encrypted_key = "--sIs_ERS_rUM--"
    print(f"SYSTEM ALERT: Main terminal is locked! Encrypted key: {encrypted_key}")
    
    correct_password = encrypted_key[::-1]
    guess = input("Enter the decrypted password: ")
    
    if guess == correct_password:
        print("[PASS] Decryption successful! Access granted.")
        return True
    else:
        print("[FAIL] Decryption failed! Intruders blocked your access.")
        return False

# ========================================================
# ★ MODULE 3: THE ROGUE PROCESS KILLER
# ========================================================
def play_level_3():
    print("\n=========================================")
    print("★ LEVEL 3: THE ROGUE PROCESS KILLER ★")
    print("=========================================")
    print("-------------------------------------------")
    print("|PROCESS NAME|    PID     |   CPU USAGE   |")
    print("-------------------------------------------")
    print("|  systemd   |     1      |      0.0%     |")
    print("|  nginx     |    1204    |      1.5%     |")
    print("|  postgres  |    2405    |      0.8%     |")
    print("|  xmrig_mine|    9945    |      99.9%    |")
    print("-------------------------------------------")
    
    target_pid = int(input("Enter PID of rogue process: "))
    kill_signal = int(input("Enter Kill Signal number: "))
    
    if target_pid == 9945 and kill_signal == 9:
        print("[PASS] SIGKILL successfully bypassed frozen locks. Process terminated. Server saved!")
        return True
    else:
        print("[FAIL] Incorrect target or signal! The server overloaded and crashed.")
        return False

# ========================================================
# ★ THE MAIN GAME ORCHESTRATOR
# ========================================================
def run_game():
    print("\n=========================================================")
    print("★ KAIF'S CYBER SECURITY WARGAME ★")
    print("=========================================================\n")
    print("Welcome, SRE Operator. Your mission is to secure our global cloud infrastructure.")
    print("You must clear all three levels to bypass the hacker's intrusion.\n")
    
    # Run Level 1
    if not play_level_1():
        print("\n[GAME OVER] Security breach detected. Infrastructure compromised.")
        return
        
    # Run Level 2
    if not play_level_2():
        print("\n[GAME OVER] Cryptographic lockout. System terminals bricked.")
        return
        
    # Run Level 3
    if not play_level_3():
        print("\n[GAME OVER] Core database crash. Server melted.")
        return
        
    # Victory Screen
    print("\n=========================================================")
    print("★ CONGRATULATIONS, GENERAL KAIF! ★")
    print("YOU HAVE SUCCESSFULLY SECURED THE ENTIRE INFRASTRUCTURE!")
    print("=========================================================")

if __name__ == "__main__":
    run_game()