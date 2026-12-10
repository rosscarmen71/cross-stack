"""A tiny app: `python3 greet.py <name>` prints a greeting."""
import sys


def main(argv):
    name = argv[1] if len(argv) > 1 else "you"
    print("Hello, %s!" % name)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
