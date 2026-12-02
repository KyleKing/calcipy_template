"""Post-Generation Script to be run from Copier."""

import shutil
from pathlib import Path


def _log(message: str | list[str]) -> None:
    print(message)  # ruff:ignore[print]


def cleanup() -> None:
    """Remove files and folders that are no longer used."""
    remove_list = Path('remove-if-found.txt')
    if not remove_list.is_file():
        return
    for line in remove_list.read_text(encoding='utf-8').split('\n'):
        if not line:
            continue
        pth = Path(line)
        if pth.is_file():
            _log(f'Removing: {pth}')
            pth.unlink()
        elif pth.is_dir():
            _log(f'Deleting: {pth}')
            shutil.rmtree(pth)
    remove_list.unlink()


def delete_myself() -> None:
    """Delete this file after completing the main script."""
    Path(__file__).unlink()


if __name__ == '__main__':
    _log('Running self-deleting post-setup script.')
    cleanup()
    delete_myself()
