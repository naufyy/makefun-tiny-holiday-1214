import os

ENTRY = 'Second-Sock Day: wear the odd sock proudly, and leave its partner on the radiator like a tiny flag.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
