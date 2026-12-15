"""4칙연산 계산기 (담당: 이열형)  실행: python3 -m src.calculator"""
OPERATIONS = {}
# ---- 연산 등록: 각 담당자가 이 아래에 2줄씩 추가 ----
from src.division_utils import divide
OPERATIONS['/'] = divide
from src.multiplication_utils import multiply
OPERATIONS['*'] = multiply
from src.subtraction_utils import subtract
OPERATIONS['-'] = subtract
from src.addition_utils import add
OPERATIONS['+'] = add


if __name__ == '__main__':
    a = float(input('숫자1: '))
    op = input('연산자(+ - * /): ')
    b = float(input('숫자2: '))
    print(OPERATIONS[op](a, b))
