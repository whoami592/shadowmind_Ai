def show_banner():
    print("""
�������+��+  ��+ �����+ ������+  ������+ ��+    ��+���+   ���+��+���+   ��+������+
��+----+���  �����+--��+��+--��+��+---��+���    �������+ ������������+  �����+--��+
�������+�������������������  ������   ������ �+ �����+����+��������+��+ ������  ���
+----�����+--�����+--������  ������   ���������+������+��++���������+��+������  ���
�����������  ������  ���������+++������+++���+���++��� +-+ ��������� +�����������++
+------++-+  +-++-+  +-++-----+  +-----+  +--++--+ +-+     +-++-++-+  +---++-----+

        ShadowMind AI
        Coded by Mr Sabaz Ali Khan
    """)
def think(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hello, I am ShadowMind AI. Ready to execute."

    elif "your name" in user_input:
        return "My name is ShadowMind AI, created by Mr Sabaz Ali Khan."

    elif "time" in user_input:
        from datetime import datetime
        return datetime.now().strftime("Current time: %H:%M:%S")

    elif "exit" in user_input:
        return "shutdown"

    else:
        return "Command not recognized. Awaiting further input."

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
