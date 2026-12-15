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
sleep(1)
print('Gostei de você, agora vamos inverter, agora é você que vai escolher um número e eu vou tentar adivinhar!')
sleep(1)
num = int(input('\033[34mEscolha um número entre 0 e 1000 para eu tentar adivinhar: \033[0m'))
c = randint(0,1000)
mn = 0
mx = 1000
sleep(1)
print(f'Você escolheu o número {c}?')
print(f'\033[34mEu estou entre {mn} e {mx}\033[0m')
print('Sim, Mais ou Menos')
r = str(input('Digite sua resposta: ')).strip().upper()
if r == 'MAIS':
    mn = c+1
elif r == 'MENOS':
    mx = c-1
while r != 'SIM':
    while r == 'MAIS':
        c = randint(mn, mx)
        print(f'Você escolheu o número {c}?')
        print(f'\033[34mEu estou entre {mn} e {mx}\033[0m')
        print('Sim, Mais ou Menos')
        r = str(input('Digite sua resposta: ')).strip().upper()
        if r == 'MENOS':
            mx = c-1
            break
        else:
            mn = c+1
    while r == 'MENOS':
        c = randint(mn, mx)
        print(f'Você escolheu o número {c}?')
        print(f'\033[34mEu estou entre {mn} e {mx}\033[0m')
        print('Sim, Mais ou Menos')
        r = str(input('Digite sua resposta: ')).strip().upper()
        if r != 'SIM' and c == num:
            sleep(2)
            print('\033[30m...')
            sleep(1)
            print('...')
            print('não minta para mim\033[0m')
            break
        if r == 'MAIS':
            mn = c+1
            break
        else:
            mx = c-1
if c != num:
    print('Espera...')
    sleep(1.5)
    print(f'Você mentiu, seu número era {num}')
    print('Eu vou te achar')
    sleep(1)
    print('Não adianta correr')
    sleep(1)
    print('...')
    sleep(2)
    print('...')
    sleep(3)
    print('Não olhe para trás')
else: 
    print('Eu acertei, o seu número é \033[31m{}\033[0m'.format(c))
