def main():
    def perestanovki(posl):
        if len(posl) == 0: #если последовательность пустая, возвращаем пустой список
            return [[]]
        vse_perestanovki = [] #создаем пустой список для хранения всех перестановок
        for i in range(len(posl)): #перебираем каждый элемент в последовательности
            first = posl[i]
            ostavsiesya = posl[:i] + posl[i+1:] #создаём новую последовательность без текущего элемента
            for n in perestanovki(ostavsiesya): #добавляем текущий элемент в начало каждой перестановки
                vse_perestanovki.append([first] + n)
        return vse_perestanovki #возвращаем список всех перестановок
    n = list(input('Введите список без пробелов и знаков препинания: '))
    int_n = []
    for i in n:
        int_n.append(int(i))
    for i in perestanovki(int_n): 
        print(i)
if __name__ == '__main__': #если скрипт запущен как основная программа, вызываем функцию main
    main()