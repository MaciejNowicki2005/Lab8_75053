import numpy as np
import matplotlib.pyplot as plt
import random


def zad1():
    kategorie = ['Motoryzacja', 'Kosmetyki', 'Dom',"Rodzina"]
    wartosci = [236, 2954, 9321, 567]
    plt.bar(kategorie, wartosci)
    plt.show()


def zad2():
    try:
        kategorie = ['Motoryzacja', 'Kosmetyki', 'Dom', "Rodzina"]
        udzial = [10, 20, 50, 10]
        color = ['skyblue', 'lightgreen',
                 'lightcoral', 'gold']
        suma = 0
        for wartosci in udzial: suma = suma + wartosci
        if suma < 100:
            kategorie.append('Nieskategoryzowano')
            udzial.append(100 - suma)
            color.append('red')
        elif suma > 100:
            raise ValueError

        plt.pie(udzial, labels=kategorie,
                autopct='%1.f%%', startangle=90,
                colors=color, shadow=True)
        plt.title('Udział w kategoriach')
        plt.show()
    except ValueError:
        print("Wykryto blad danych(suma>100)...")


def zad3():
    x = [1, 2, 3, 4, 5]
    y = [80, 70, 50, 50, 60]
    plt.scatter(x, y)
    plt.xlabel("Czas")
    plt.ylabel("Prędkość")
    plt.show()


def zad4():
    def wartosc_liczby_bin(wagi, liczba_bin):
        suma = 0
        for i in range(len(wagi)):
            suma = suma + liczba_bin[i] * wagi[i]
        return suma

    potegi = []
    for i in range(7, -1, -1):
        potegi.append(2**i)

    wagi = np.array(potegi)

    liczba_bin = np.array([], dtype=int)
    for i in range(len(wagi)):
        liczba_bin = np.append(liczba_bin, random.randint(0, 1))

    print("Wagi:", wagi)
    print("Liczba binarna:", liczba_bin)
    print("Wartosc liczby binarnej w sys. 10:",
          wartosc_liczby_bin(wagi, liczba_bin))


def zad5():
    dol = int(input("Podaj dolny zakres liczb do wstawienia do tablicy:"))
    gor = int(input("Podaj górny zakres liczb do wstawienia do tablicy:"))
    m1 = np.random.randint(dol, gor, size=(5, 5))

    print("Największy element:", m1.max())
    print("Najmniejszy element:", m1.min())

    print("Maksima wierszy:", m1.max(axis=1))
    print("Maksima kolumn:", m1.max(axis=0))

    print("Sumy wierszy:", m1.sum(axis=1))


def zad6():
    m2 = np.zeros((3,3),dtype=int)

    print("A) Dolny wiersz jedynek:")
    a = m2.copy()
    a[2, :] = 1
    print(a)

    print("B) Wycięcie środkowe dolne:")
    b = m2.copy()
    b[1:, 1] = 1
    print(b)

    print("C)Dwa dolne wiersze:")
    c = m2.copy()
    c[1:, :] = 1
    print(c)

    print("D)Dwa razy po 1x2 po lewej i prawej:")
    d = m2.copy()
    d[:2, [0, 2]] = 1
    print(d)

    print("E) Kwadrat prawy dół:")
    e = m2.copy()
    e[1:, 1:] = 1
    print(e)


def zad7():
    def zamiana(macierz):
        return 1 - macierz

    m3 = np.zeros((5,5), dtype=int)

    print("Macierz domyślna:", m3)

    m3[0, :] = 1
    m3[4, :] = 1
    m3[:, 0] = 1
    m3[:, 4] = 1

    print("Macierz obramowana jedynkami:", m3)

    print("Macierz zamieniona 1-0 i odwrotnie:", zamiana(m3))


def zad8():
    dol = int(input("Podaj dolny zakres liczb do wstawienia do tablicy:"))
    gor = int(input("Podaj górny zakres liczb do wstawienia do tablicy:"))
    m4 = np.random.randint(dol,gor,size=(5,5))

    print("___: Przykladowa macierz :___")
    print(m4)

    wieksze = m4[m4 > 20]

    print("Większe:", wieksze)
    print("Ile?", wieksze.size)
    print("Srednia:", m4.mean())


while True:
    try:
        nr_zad = int(input("Wybierz które zadanie chcesz sprawdzić, wpisując numer 1-8, 0 zakończy działanie programu:"))
        if nr_zad == 1:
            zad1()
        elif nr_zad == 2:
            zad2()
        elif nr_zad == 3:
            zad3()
        elif nr_zad == 4:
            zad4()
        elif nr_zad == 5:
            zad5()
        elif nr_zad == 6:
            zad6()
        elif nr_zad == 7:
            zad7()
        elif nr_zad == 8:
            zad8()
        elif nr_zad == 0:
            quit()
        elif nr_zad > 8 or nr_zad < 0:
            print("Nie istnieje zadanie o takim numerze...Spróbuj jeszcze raz:")
    except ValueError:
        print("Błędny znak...Spróbuj ponownie")



