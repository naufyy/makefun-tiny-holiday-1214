import os

ENTRY = (
    "Second-Sock Day: wear the lone sock the dryer gave back, "
    "and its missing mate will surface in the basket you already checked twice."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
