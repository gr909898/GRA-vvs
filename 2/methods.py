#inpmass = []
lvltext = ['Уровень 1. Вы можете выбрать 1 из 3 методов изменения строки. 1-й: upper().Он переведет все символы строки в верхний регистр. Второй - lower(). Он, наоборот, переводит символы в нижний регистр. 3-й capitalize() переводит первый символ строки в верхний регистр, остальные - в нижний.\nПример: hELLO WORLD.capitalize() = Hello world\nhElLO wOrLd.capitalize() = hello world\nhElLO wOrLd.capitalize() = HELLO WORLD\nДай мне строку и номер метода.',
           'уровень 2. Вы можете выбрать 1 из 3 методов работы со строкой. 1-й: find(s). Он ищет позицию первого вхождения символа, введенного в скобки и возвращает индекс этого вхождения. 2-й: replace(s1, s2). Он заменяет одну последовательность символов строки на другую. 3-й: count(s1, s2). Он считает, сколько раз в строке встречается подстрока.\nПример: Ботать это круто. Очень круто.find(круто) = 11\nБотать это круто. Очень круто.replace(круто, к) = Ботать это к. Очень к\nБотать это круто. Очень круто.count(круто) = 2',
           'Уровень 3. Вы можете выбрать 1 из 2 методов работы со строкой. 1-й: split(argument). Он разделяет строку на подстроки и объединяет их в массив. В качестве разделителя он использует аргумент. 2-й: join(argument). Он применяется к списку строк, перечисляя его элементы через аргумент. Также можно указать методу значение 3, тогда сначала произойдет разделение введенной строки по \nПример: 1,2,3,4.split(,) = 1 2 3 4\n[1, 2, 3, 4].join(,) = 1,2,3,4',
           'Уровень 4. Вы можете выбрать метод работы со строкой. 1-й: isdigit(). Он определяет, если строка является последовательностью цифр. 2-й: isalpha(). Он определяет, если в строке есть сугубо буквы алфавита. 3-й: strip(). Он удаляет все пробелы, стоящие до первого элемента строки (до первого не пробела) и после последнего элемента строки (после последнего не пробела).',
           'Уровень 5. ПРобелы мз начала и из конца строки удалятся, после чего строка разделится на подстроки по символу";" и все ее буквы станут заглавными']

def methoduse1(inpstr, inpmethod):
    if (inpmethod == 1):
        return(inpstr.upper())
    if (inpmethod == 2):
        return(inpstr.lower())
    if (inpmethod == 3):
        return(inpstr.capitalize())

def methoduse2(inpstr, inpmethod):
    if (inpmethod == 1):
        print("Что найти в строке?")
        what = str(input())
        return(inpstr.find(what))
    if (inpmethod == 2):
        print("Что заменить на что в строке? Сначала впишите то, что нужно менять, потом то, чем заменять.")
        what = str(input())
        what2 = str(input())
        return(inpstr.replace(what, what2))
    if (inpmethod == 3):
        print("Что посчитать в строке?")
        what = str(input())
        return(inpstr.count(what))
def methoduse3(inpstr, inpmethod):
    if (inpmethod == 1):
        print("На какие части разделить строку? Напишите сначала строку, потом какой элемент нужно использовать в качестве разделителя.")
        what = str(input())
        return(inpstr.split(what))
    if (inpmethod == 2):
        print("Как перечислить строки? Впишите, через что перечислить строки.")
        what = str(input())
        return(what.join(inpstr))

def methoduse4(inpstr, inpmethod):
    if (inpmethod == 1):
        #print("Введите проверяемую строку.")
        return(inpstr.isdigit())
    if (inpmethod == 3):
        #print("Введите проверяемую строку.")
        return(inpstr.strip())
    if (inpmethod == 2):
        #print("Введите проверяемую строку.")
        return(inpstr.isalpha())

    
def methoduse5(inpstr):
    return("".join(((inpstr.upper()).strip()).split(";")))

while (1):
    lvl = int(input())
    print(lvltext[lvl-1])
    
    stringconv = str(input())
    if lvl == 1:
        method = int(input())
        print(methoduse1(stringconv, method))
    elif lvl == 2:
        method = int(input())
        print(methoduse2(stringconv, method))
    elif lvl == 3:
        method = int(input())
        print(methoduse3(stringconv, method))
    elif lvl == 4:
        method = int(input())
        print(methoduse4(stringconv, method))
    elif lvl == 5:
        print(methoduse5(stringconv))
        
    
