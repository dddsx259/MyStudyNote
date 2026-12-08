import curses
import art
import time
import string

def start(stdscr):#初始化窗口
    curses.noecho()#关闭按键自动上屏,读取按键并只在特定情况下展示它们
    curses.cbreak()#立即响应按键，而不需要按下回车键,“cbreak” 模式
    stdscr.keypad(True)#以多字节转义序列的形式返回特殊按键
    curses.curs_set(False)#光标不可见
    return

def end(stdscr):#结束游戏，并返回
    stdscr.erase()
    stdscr.addstr(art.end)
    stdscr.refresh()
    time.sleep(5)
    curses.echo()
    curses.nocbreak()
    stdscr.keypad(False)
    curses.endwin()
    return

def title(stdscr):#标题页
    stdscr.erase()
    stdscr.addstr(art.title)
    c = stdscr.getch()
    time.sleep(0.2)
    if c == 49: begin(stdscr)#'1'--ASCLL码为49
    elif c == 50:build(stdscr)
    elif c == 51:end(stdscr)
    else:
        stdscr.erase()
        stdscr.addstr('Please imput correct number 1-3')
        stdscr.refresh()
        time.sleep(2)
        title(stdscr)
    return

def begin(stdscr):
    stdscr.erase()
    stdscr.addstr(art.begin)
    stdscr.refresh()
    c = stdscr.getch()
    time.sleep(0.2)
    if c == 49:choose_level(stdscr)#'1'
    elif c == 50:title(stdscr)#'2'
    else:
        stdscr.erase()
        stdscr.addstr('Please imput correct number 1 or 2')
        stdscr.refresh()
        time.sleep(2)
        begin(stdscr)
    return

def choose_level(stdscr):
    stdscr.erase()
    stdscr.addstr(art.choose_level)
    stdscr.refresh()
    curses.echo()
    c = stdscr.getstr().decode()
    time.sleep(0.2)
    curses.noecho()
    if c.isnumeric():game(stdscr,int(c),1)
    elif c == 'q':title(stdscr)
    else:
        stdscr.erase()
        stdscr.addstr('Please imput correct number or \'q\'')
        stdscr.refresh()
        time.sleep(2)
        choose_level(stdscr)
    return

def build(stdstr):
    stdscr.erase()
    stdscr.addstr(art.build)
    stdscr.refresh()
    if c == 49:create(stdscr)#'1'
    elif c == 50:game(stdscr,0,2)#'2',
    elif c == 51:title(stdscr)#'3'
    else:
        stdscr.erase()
        stdscr.addstr('Please imput correct number 1 or 2')
        stdscr.refresh()
        time.sleep(2)
        begin(stdscr)
    return


def game(stdscr,level,gametype):
    stdscr.erase()
    stdscr.addstr('前面的区域，以后再来探索吧')
    stdscr.refresh()
    time.sleep(5)
    return

def create(stdscr):
    stdscr.erase()
    stdscr.addstr('前面的区域，以后再来探索吧')
    stdscr.refresh()
    time.sleep(5)
    return

