import curses
import art
import dddsx

stdscr = curses.initscr()
dddsx.start(stdscr)
dddsx.title(stdscr)
stdscr.refresh()
