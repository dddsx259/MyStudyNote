import time

def scheme_input():
    scheme_str = ''
    num_pare = 0
    while True:
        s = input()
        spaces = '  '
        for _ in range(7):
            s = s.replace(spaces, ' ')
            spaces += ' '
        for x in s:
            if x == '(':num_pare += 1
            if x == ')':num_pare -= 1
            scheme_str += x
        if num_pare == 0:return scheme_str

def devided(s):
    #print(repr(s))
    '''返回s的第一个非空格词汇与后续字符串，排除第一个空格'''
    for i in range(len(s)):
        if s[i] == ' ':break
        #print(i,'--->',s[i])
    #print(s[:i], '-and-',s[i+1:])
    #time.sleep(10)
    if i == len(s)-1:return s, ''
    return s[:i], s[i+1:]

def find_substr(s):
    num_pare = 0
    for i in range(len(s)):
        if s[i] == '(':num_pare += 1
        if s[i] == ')':num_pare -= 1
        if num_pare == 0:break
    if i == len(s) - 1:return s, ''
    return s[:i+1], s[i+1:]

def scheme_read(scheme_str):
    #time.sleep(1)
    if scheme_str == '':return nil
    First, Next = devided(scheme_str)
    print(f'scheme_str:{scheme_str}&&First:{First}&&Next:{Next}&&')
    if First[0] == '(':
        substr, Rest = find_substr(scheme_str)
        if Rest != '' and Rest[0] == ' ':Rest = Rest[1:]
        print(f'begin with \'(\', substr:{substr}&&Rest:{Rest}')
        return Pair(scheme_read(substr[1:]), scheme_read(Rest))
    if First[0] == ')':
        return nil
    if First[-1] == ')':
        print('end is )')
        return scheme_read(scheme_str[:len(scheme_str)-1])
    if First.isdigit():
        print('First is digit')
        return Pair(int(First), scheme_read(Next))
    if First.replace('.', '').isdigit():
        print('is floor')
        return Pair(float(First), scheme_read(Next))
    print('only symbol in Fitst')
    return Pair(First, scheme_read(Next))
def scheme_apply():
    pass

class Null:
    def __repr__(self):
        return "nil"
    
    def __srt__(self):
        return '()'
    
    def __len__(self):
        return 0

nil = Null()

class Pair:
    def __init__(self, first, rest):
        self.first = first
        self.rest = rest
    
    def __str__(self):
        return f"({self.first} {self.rest})"
    
    def __repr__(self):
        return f"Pair({repr(self.first)}, {repr(self.rest)})"
    
    def __len__(self):
        return 1 + len(self.rest)

    def __eq__(self, other):
        if not isinstance(other, Pair):return False
        return self.first == other.first and self.rest == other.rest

scheme_str_test = '(+ 1 (sb 11 1) 1)'

def main():
    while True:
        print('>', end = '')
        scheme_str = scheme_input()
        scheme_exp = scheme_read(scheme_str[1:len(scheme_str)-1])
        print(scheme_exp)
        print(repr(scheme_exp))
        pass

main()