import math
import sys

def usage(flag:str):
    if flag == "-h":
        with open('usage.txt', 'r') as f:
            print(f.read())
        return 1
    return 0

def get_data(tab:list):
    try:
        n = int(tab[1])
        a = int(tab[2])
        h = int(tab[3])
        sd = int(tab[4])
    except:
        exit(84)
    data = [n, a, h, sd, 0, n * (sd ** 2 + a ** 2), a]
    return data

def deviation(data:list, new_nbr:int):
    variance = (data[5] / data[0]) - (data[1] ** 2)
    if variance < 0:
        variance = 0
    data[3] = math.sqrt(variance)
    return data

def root_mean(data:list, new_nbr:int):
    data[5] += new_nbr ** 2
    return data 

def harmonic_mean(data:list, new_nbr:int):
    data[2] = data[0] / ( ( (data[0] - 1 ) / data[2] ) + ( 1 / new_nbr ) )
    return data

def arithmetic_mean(data:list, new_nbr:int):
    data[0] = data[0] + 1
    if data[0] == 0:
        exit(84)
    data[6] = data[1]
    data[4] = data[1]
    data[1] = ( ( data[1] *  (data[0] - 1) ) + new_nbr) / data[0]
    return data

def calc_data(data:list):
    entry = input("Enter next value: " )
    if entry == "END":
        exit(0)
    try:
        new_nbr = int(entry)
    except:
        return None
    data = arithmetic_mean(data, new_nbr)
    data = root_mean(data, new_nbr)
    data = harmonic_mean(data, new_nbr)
    data = deviation(data, new_nbr)
    return data

def display_result(data:list):
    print("\033[7m    Number of value:           ",data[0], "                                                                                                     \033[0m")
    print("\033[7m    Standard deviation:        ", "%.2f                                                                                                      \033[0m"%(data[3]))
    print("\033[44m    Arithmetic mean:           ","%.2f                                                                                                     \033[0m"%(data[1]))
    print("\033[44m    Root mean square:          ","%.2f                                                                                                     \033[0m"%(math.sqrt(data[5] / data[0])))
    print("\033[41m    Harmonic mean:             ","%.2f                                                                                                     \033[0m"%(data[2]))
    print("\033[41m                                                                                                                                           \033[0m")
    print()

def main(tab:list):
    if len(tab) < 2:
        print("Bad usage")
        exit(84)
    if usage(sys.argv[1]) == 1:
        exit(0)
    if len(tab) != 5:
        exit(84)
    data = get_data(tab)
    while data != None :
        data = calc_data(data)
        if data != None:
            display_result(data)
    exit(84)

main(sys.argv)