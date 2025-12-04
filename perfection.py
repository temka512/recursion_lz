def main():
    def is_perfect_number(number, i=1):
        if i == number: #если число равно делителю, возвращаем 0
            return 0
        if number % i == 0: #проверяем, или число делится нацело на i 
            return i + is_perfect_number(number, i + 1) #возвращаем делитель + дальше рекурсивно ищем делители
        else:
            return is_perfect_number(number, i + 1) #дальше рекурсивно ищем делители
    chislo = int(input('Введите число для проверки: '))
    p = (is_perfect_number(chislo)) == chislo
    print(p)
if __name__ == '__main__': #если скрипт запущен как основная программа, вызываем функцию main
    main()