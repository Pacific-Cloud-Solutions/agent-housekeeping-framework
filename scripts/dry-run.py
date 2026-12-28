"""Simulate one claim. Does not resolve targets, prove ownership or authorize cleanup."""
import sys
from validate import main

if __name__ == '__main__':
    sys.exit(main(simulate=True))
