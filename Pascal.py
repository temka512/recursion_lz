def Pascal(n):
    if n == 0: #если уровень равен 0, то возвращаем [1]
        return [1]
    else:
        spisok = [1]
        for i in range(len(Pascal(n - 1)) - 1): #рекурсивно заполняем spisok
            spisok.append(Pascal(n - 1)[i] +  Pascal(n - 1)[i + 1])    
        spisok.append(1)
        return spisok

def main():                                      
    n = int(input('Введите уровень треугольника Паскаля: '))
    for i in range(n):
        print(Pascal(i))

if __name__ == "__main__":    #если скрипт запущен как основная программа, вызываем функцию main                         
    main()