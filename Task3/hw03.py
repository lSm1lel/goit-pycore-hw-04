import sys
from pathlib import Path
from colorama import Fore, init

init(autoreset=True)


def show_directory(path, level=0):
    for item in path.iterdir():
        if item.is_dir():
            print("    " * level + Fore.BLUE + f"📂 {item.name}")
            show_directory(item, level + 1)
        else:
            print("    " * level + Fore.GREEN + f"📄 {item.name}")


def main():
    if len(sys.argv) < 2:
        print("Вкажіть шлях до директорії.")
        return

    path = Path(sys.argv[1])

    if not path.exists():
        print("Шлях не існує.")
        return

    if not path.is_dir():
        print("Це не директорія.")
        return

    print(Fore.YELLOW + f"📦 {path.name}")
    show_directory(path)


if __name__ == "__main__":
    main()