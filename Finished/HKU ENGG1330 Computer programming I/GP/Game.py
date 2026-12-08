import curses
def start():
    stdscr = curses.initscr()
    curses.noecho() #通常使用noecho()使屏幕停止输出无关内容
    curses.cbreak() #应用程序通常也需要立即响应键，而不需要按Enter键;这称为cbreak模式，与通常的缓冲输入模式相反
    stdscr.keypad(True)#终端通常返回特殊的键，如光标键或导航键，如Page Up和Home，作为多字节转义序列。虽然您可以编写应用程序来期望这样的序列并相应地处理它们，但是curses可以为您做到这一点，返回一个特殊的值，比如curss . key_left。要让Curses生效，你必须启用键盘模式
    begin_x = 17; begin_y = 85
    height = 5; width = 40
    win = curses.newwin(height, width, begin_y, begin_x)

def end():
    curses.nocbreak()
    stdscr.keypad(False)
    curses.echo()
    curses.endwin()

def main():
    curses.initscr()
    print(curses.LINES,curses.COLS)
   #start()


main()
#python Game.py
