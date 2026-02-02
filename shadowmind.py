from banner import show_banner
from brain import think

def main():
    show_banner()
    print("ShadowMind AI initialized...\n")

    while True:
        user = input(">> ")
        response = think(user)

        if response == "shutdown":
            print("ShadowMind AI shutting down...")
            break

        print("AI:", response)

if __name__ == "__main__":
    main()
