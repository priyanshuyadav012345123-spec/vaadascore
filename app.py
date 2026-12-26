"""Server entry point for the VaadaScore backend."""

import time

from pipeline.db import init_db


def main():
    init_db()
    print("VaadaScore backend is running!")
    try:
        while True:
            time.sleep(60)
    except KeyboardInterrupt:
        print("\nVaadaScore backend stopped.")


if __name__ == "__main__":
    main()
