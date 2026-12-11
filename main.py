# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def main(url):
    print(url)
    import requests


if __name__ == '__main__':
    import sys
    args = sys.argv[1:]
    if not args:
        print("Usage: python main.py url")
        exit(1)
    main(sys.argv[0])

