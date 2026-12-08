#tab 的 ascll码是 9；
#在‘words.txt’中创建单词本，
import os

sections = '''
1 -- 添加词汇
2 -- 翻阅单词表
3 -- 背单词
4 -- 离开
: '''

def read_words(file_read):
    my_words = []
    rl = file_read.readlines()
    for my_word in rl:
        my_word = my_word[:len(my_word)-1]
        my_words.append(my_word.split('\t'))
    return my_words

def save(my_words):
    file_write = open('words.txt','w',encoding='utf-8')
    s = ''
    for my_word in my_words:
        s += str(my_word[0])+'\t'+str(my_word[1])+'\n'
    file_write.write(s)
    return

def add_words(file_read):
    my_words = read_words(file_read)
    while True:
        print('输入单词，输入114514用来退出')
        word = input()
        if word == '114514':break
        is_in = False
        for w in my_words:
            if w[0].lower() == word.lower():
                is_in = True
                break
        if is_in:
            print(f'{word}原先的释义是： {w[1]}')
            print('按1以保存新释义')
            print('按2跳过')
            choose = int(input())
            if choose == 1:
                w[1] = input('输入释义: ')
                print(f'现在 {word} 的释义是: {w[1]}')
        else:
            meaning = input('输入释义: ')
            my_words.append([word,meaning])
            print(f'现在 {word} 的释义是: {meaning}')
        save(my_words)
    return

def output_words(file_read):
    my_words = read_words(file_read)
    for my_word in my_words:
        print(f'{my_word[0]}    {my_word[1]}')
    return
1
def study(file_read):
    return

def main():
    file_read = open('words.txt','r',encoding='utf-8')
    choose = int(input(sections))
    if choose == 1:
        add_words(file_read)
    elif choose == 2:
        output_words(file_read)
    elif choose == 3:
        study(file_read)
            
main()