import multiprocessing
import random
import time

sem = None
tocha = True
pedra = True
porta = 1

def init(s, val, v, valo):
    global sem, tocha, pedra, porta

    sem = s
    tocha = val
    pedra = v
    porta = valo

def passando(id, dist):
    global sem
    global tocha
    global pedra
    global porta

    t = False

    while (dist <= 2000):
        dist = dist + random.randint(2, 4)
        print(f'O calaveiro {id} percorreu {dist} metros!')
        time.sleep(0.05)
        if (498 <= dist <= 502):
            with sem:
                if tocha.value == True:
                    dist = dist + 2
                    t = True
                    tocha.value = False
        
        if (1498 <= dist <= 1502):
            with sem:
                if t == False:
                    if pedra.value == True:
                        dist = dist + 2
                        pedra.value = False

    print(f'O cavaleiro {id} chegou ao final do corredor!')
    print(f'O cavaleiro {id} pegou uma porta')

    with sem:
        if (0 < porta.value < 4):
            n = random.randint(1,2)
            if n == 2:
                porta.value = -1
                print(f'O cavaleiro {id} chegou a saída!')
            else:
                porta.value = porta.value + 1

        elif porta.value == 4:
            print(f'O cavaleiro {id} chegou a saída!')

        else:
            print(f'O cavaleiro {id} foi devorado por um monstro!')

def main():
    processos = 4
    params = [0] * processos

    for i in range(processos):
        params[i] = (i + 1, 0)

    valor = multiprocessing.Value('i', 0)
    valo = multiprocessing.Value('i', 0)
    valoor = multiprocessing.Value('i', 0)

    with multiprocessing.Manager() as manager:
        semaforo = manager.Semaphore(1)
        with multiprocessing.Pool(processes=processos, initializer=init, initargs=(semaforo, valor, valo, valoor)) as pool:
            pool.starmap(passando, params)

if __name__ == '__main__':
    main()
