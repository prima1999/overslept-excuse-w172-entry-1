import os as _os
import stat as _stat

FIRST_HALF = "I dreamed I woke, showered, commuted, and got fired by 9"
SECOND_HALF = "so vividly that waking at 10 felt like skipping the rerun."
DEST_FOLDER = "/output"
DEST_FILE = "entry.txt"


def compose_excuse():
    return FIRST_HALF + " — " + SECOND_HALF


def empty_folder(folder):
    for entry_name in _os.listdir(folder):
        entry_path = _os.path.join(folder, entry_name)
        if _os.path.isfile(entry_path):
            _os.remove(entry_path)


def run():
    _os.makedirs(DEST_FOLDER, exist_ok=True)
    empty_folder(DEST_FOLDER)
    destination = _os.path.join(DEST_FOLDER, DEST_FILE)
    with open(destination, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(compose_excuse() + "\n")
    _os.chmod(destination, _stat.S_IRUSR | _stat.S_IWUSR | _stat.S_IRGRP | _stat.S_IROTH)


if __name__ == "__main__":
    run()
