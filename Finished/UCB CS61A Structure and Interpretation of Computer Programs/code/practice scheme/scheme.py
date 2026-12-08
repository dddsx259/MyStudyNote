text = """目前只完成了scheme基础的写入，将前缀表达式改为Pair对嵌套，以及加减乘除的四则运算，剩下的以后再弄""""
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

def divide(scheme_str):
    scheme_str = scheme_str.lstrip(' ')
    print(f'scheme_str:<{scheme_str}>')
    if len(scheme_str) == 0:return []
    if scheme_str[0] in '()\',\"':return [scheme_str[0]] + divide(scheme_str[1:])
    First = scheme_str.split(' ')[0].split(')')[0]
    if len(First) == len(scheme_str):Rest = ''
    else:Rest = scheme_str[len(First):].lstrip(' ')
    print(f'First:<{First}>,Rest:<{Rest}>')
    #开始判断First类型(整数，小数，字符串)
    if First.isdigit():return [int(First)] + divide(Rest)#integar
    if First.replace('.', '').isdigit():return [float(First)] + divide(Rest)#decimal
    return [First] + divide(Rest)#str

def find_corr_pare(Rest_List):
    num = 1
    for i in range(len(Rest_List)):
        if Rest_List[i] == '(':num += 1
        if Rest_List[i] == ')':num -= 1
        if num == 0:break
    if i == len(Rest_List):return Rest_List, []
    return Rest_List[:i+1], Rest_List[i+1:] 

def scheme_read(scheme_list, isFirst = False, isIn = False): 
    if len(scheme_list) == 0:return nil
    First, Rest = scheme_list[0], scheme_list[1:]
    print(f'First=<{First}>, Rest=<{Rest}>')
    if First == '(':
        Rest_corr, Rest = find_corr_pare(Rest)
        print(f'Rest_coor=<{Rest_corr}>, Rest(New)=<{Rest}>')
        return Pair(scheme_read(Rest_corr), scheme_read(Rest))
    if First == ')':return nil
    return Pair(First, scheme_read(Rest))

def scheme_calc(exp):
    print(exp)
    if isinstance(exp, Pair):
        assert exp.first in OPERATIONS,f"Exception: variable {exp.first} is not bound"
        return OPERATIONS[exp.first](exp.rest)
    if type(exp) in [int, float]:return exp
    
def addition(argu):
    print(f'argu:<{argu}>')
    if type(argu) in [int, float]:return argu
    if isinstance(argu, Pair):
        if argu.rest == nil:return scheme_calc(argu.first)
        assert not type(argu.first) is [int, float, Pair],f"Exception in +: {argu.first} is not a number"
        return  scheme_calc(argu.first) + addition(argu.rest)

def subtraction(argu):
    assert type(argu.first) in [int, float, Pair],f"Exception in -: {argu.first} is not a number"
    if argu.rest == nil:return -argu.first
    return scheme_calc(argu.first) - addition(argu.rest)

def multiplication(argu):
    print(f'argu:<{argu}>')
    if type(argu) in [int, float]:return argu
    if isinstance(argu, Pair):
        if argu.rest == nil:return scheme_calc(argu.first)
        assert not type(argu.first) is [int, float, Pair],f"Exception in *: {argu.first} is not a number"
        return  scheme_calc(argu.first) * multiplication(argu.rest)

def division(argu):
    print(argu)
    assert type(argu.first) in [int, float, Pair],f"Exception in /: {argu.first} is not a number"
    if argu.rest == nil:
        assert argu.first != 0,f'Exception in /: undefined for 0'
        return 1/argu.first
    m = multiplication(argu.rest)
    assert m != 0,f'Exception in /: undefined for 0'
    return scheme_calc(argu.first) / m

def def_if(argu):
    pass

def def_define(argu):
    pass

OPERATIONS = {'+':addition, '-':subtraction, '*':multiplication, '/':division, 'if':def_if, 'define':def_define}

class Null:
    def __repr__(self):
        return "nil"
    
    def __str__(self):
        return '()'
    
    def __len__(self):
        return 0

nil = Null()

class Pair:
    def __init__(self, first, rest):
        self.first = first
        self.rest = rest
    
    def __str__(self):
        s = '(' + str(self.first)
        x = self.rest
        while isinstance(x, Pair):
            s += ' ' + str(x.first)
            x = x.rest
        if x != nil:return s + f' {x})'
        return s + ')'
    
    def __repr__(self):
        return f"Pair({repr(self.first)}, {repr(self.rest)})"
    
    def __len__(self):
        return 1 + len(self.rest)

    def __eq__(self, other):
        if not isinstance(other, Pair):return False
        return self.first == other.first and self.rest == other.rest

scheme_str_test = '(+ 1 ,(sb 11 1 1.11 aaa \'a) 1 \'(+ 1 1 (+ 1 1)))'

def main():
    while True:
        #print(Pair('+', Pair(Pair('*', Pair(3, Pair(4, nil))), Pair(5, nil))))#测试
        print('>', end = '')
        scheme_str = scheme_input()
        scheme_list = divide(scheme_str)
        scheme_exp = scheme_read(scheme_list)
        if isinstance(scheme_exp,  Pair):scheme_exp = scheme_exp.first
        print(scheme_exp)
        print(repr(scheme_exp))
        print(scheme_calc(scheme_exp))
        #break
        pass

main()