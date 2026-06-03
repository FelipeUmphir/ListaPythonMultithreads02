import multiprocessing
import random
import time

sem = None
sema = None

def init(s, se):
    global sem
    global sema

    sem = s
    sema = se

def decolagem(id, pista):
    global sem
    global sema

    with sem:
        print(f'O avião {id} está na área de decolagem da pista {pista}!')
        with sema:
            print(f'O avião {id} está preparando para decolar!')
            print(f'O avião {id} está em fase de manobrar!')
            time.sleep(random.uniform(0.3, 0.7))
            print(f'O avião {id} está em fase de taxiar!')
            time.sleep(random.uniform(0.5, 1))
            print(f'O avião {id} está em fase de decolagem!')
            time.sleep(random.uniform(0.6, 0.8))
            print(f'O avião {id} está em fase de afastamento!')
            time.sleep(random.uniform(0.3, 0.8))
            print(f'O avião {id} decolou!')

def main():
    processos = 12
    pistas = ['Norte', 'Sul']
    parametro = [0] * processos

    for i in range(processos):
        id = i + 1
        parametro[i] = (id, random.choice(pistas))

    with multiprocessing.Manager() as manager:
        semaforo = manager.Semaphore(4)
        sema = manager.Semaphore(1)
        with multiprocessing.Pool(processes=processos, initializer=init, initargs=(semaforo, sema)) as pool:
            pool.starmap(decolagem, parametro)

if __name__ == '__main__':
    main()
