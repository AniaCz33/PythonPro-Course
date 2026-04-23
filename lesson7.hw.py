#2 
oceny={
    "Jan":4,
    "Anna": 5,
    "Piotr":3,
    "Kasia": 4
}
sorted_by_values_desc = dict(sorted(oceny.items(), key=lambda item: item[1], reverse=True))
print("Sortowanie po wartościach malejąco:", sorted_by_values_desc)

#3
imiona=["anna","piotr","kasia"]
wielkie_litery=list(map(str.upper , imiona))
print("lista wielkimi literami:", wielkie_litery)

#4
 
def czy_pierwsza(n):
    # Liczby mniejsze niż 2 nie są pierwsze
    if n < 2:
        return False
    # Sprawdzamy dzielniki do pierwiastka z n
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Lista liczb do przefiltrowania
liczby = list(range(1, 30))

# Użycie filter() do wybrania liczb pierwszych
czy_pierwsza = list(filter(czy_pierwsza, liczby))

print("Liczby pierwsze:", czy_pierwsza)    

5! Nie wiem jak wykonać

liczby=[1,2,3,4,5]

 
6! Nie wychodzi mi to zadanie, proszę o podpowiedź 
def stworz_licznik(n):
       
    liczba = 0  

    def licznik():
        nonlocal liczba  
        liczba += 1
        return liczba

    return licznik
licznik2=stworz_licznik(2)
licznik5=stworz_licznik(5)

print(licznik2(10))
print(licznik5(10))


     
#7 zadanie 7 pominęłam bo chyba o dekoratorze nie mówiliśmy

#8
liczby = [-5, 2, 8, -1, 0, 10]
dodatnie = list(
    map(
        lambda x: x ** 2,                 # krok map: kwadrat liczby
        filter(lambda x: x > 0, liczby)  # krok filter: tylko dodatnie
    )
)
print("Liczby dodatnie:", list(filter(lambda x: x > 0, liczby)))
print("Kwadraty liczb dodatnich:", dodatnie)  

#9 zadanie 9 pominęłam bo chyba o dekoratorze nie mówiliśmy

#10
użytkownicy = [
    {"imie": "Jan", "wiek": 30, "aktywny": True},
    {"imie": "Anna", "wiek": 17, "aktywny": False},
    {"imie": "Piotr", "wiek": 25, "aktywny": True}
]
#  Filtruje osoby, którzy mają 18 lat i wiecej 
dorośli = filter(lambda użytkownicy: isinstance(użytkownicy.get("wiek"), int) and użytkownicy["wiek"] >= 18, użytkownicy)

#  Mapuje wynik na listę imion
imiona = list(map(lambda użytkownicy: użytkownicy.get("imie","wiek"), dorośli))

# Wyświetlam wynik
print(imiona)    

 
     
        