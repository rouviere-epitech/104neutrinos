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
    data = [n, a, h, sd, 0]
    return data

def root_mean(data:list, new_nbr:int):
    return data

def harmonic_mean(data:list, new_nbr:int):
    return data

def arithmetic_mean(data:list, new_nbr:int):
    data[0] = data[0] + 1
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
    return data

def display_result(data:list):
    print("    Number of value:\t", data[0])
    print("    Standard deviation:\t", "%.2f" % (data[4]))
    print("    Arithmetic mean:\t", "%.2f" % (data[1]))
    print("    Root mean square:\t", "%.2f" % (data[2]))
    print("    Harmonic mean:\t", "%.2f" % (data[3]))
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