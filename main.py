import os


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write("Hire me: I read the entire error before panicking, show my work, and when I'm wrong I leave a commit history, not an alibi — unlike the spinner I once apologized to for three hours." + "\n")


if __name__ == "__main__":
    main()
