from random import randint
from time import sleep
c = randint(0,100)
cont = 1
while True:
    num = int(input('\033[34mEu escolhi um número entre 0 e 100, tente adivinhar\033[0m: '))
    if num == c:
        print('\033[32mPensando...\033[0m')
        sleep(1)
        print('Você acertou, muito bem!!')
        break
    elif num < c:
        print('\033[32mPensando...\033[0m')
        sleep(1)
        print('\033[31mMuito baixo, tente novamente\033[0m')
        cont +=1
    elif num > c:
        print('\033[32mPensando...\033[0m')
        sleep(1)
        print('\033[31mMuito alto, tente novamente\033[0m')
        cont +=1
print(f'Você acertou em {cont} tentativas!')
print('Eu escolhi o número \033[31m{}\033[0m'.format(c))