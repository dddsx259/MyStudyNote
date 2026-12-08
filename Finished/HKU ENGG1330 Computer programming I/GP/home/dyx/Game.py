import curses
import art
import time
import string
import dddsx

def main():
    stdscr = curses.initscr()
    dddsx.start(stdscr)
    dddsx.title(stdscr) 

if __name__ == "__main__":
    main()
