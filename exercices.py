# exo1 : Fibonacci
print("--- exo1 : Fibonacci ---")
a, b = 0, 1

while b < 50:
    print(b)
    a, b = b, a + b


# exo2 : Divisibles
print("\n--- exo2 : Divisibles ---")
resultat = []

for n in range(1500, 2701):
    if n % 7 == 0 and n % 5 == 0:
        resultat.append(str(n))

print(",".join(resultat))


# exo3 : Pairs et impairs
print("\n--- exo3 : Pairs et impairs ---")
nombres = (1, 2, 3, 4, 5, 6, 7, 8, 9)
pairs = 0
impairs = 0

for n in nombres:
    if n % 2 == 0:
        pairs += 1
    else:
        impairs += 1

print(f"Nombre de nombres pairs : {pairs}")
print(f"Nombre de nombres impairs : {impairs}")


# exo4 : FizzBuzz
print("\n--- exo4 : FizzBuzz ---")
for n in range(1, 51):
    if n % 3 == 0 and n % 5 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)


# exo5 : Médiane
print("\n--- exo5 : Médiane ---")
n1 = float(input("Premier nombre : "))
n2 = float(input("Deuxième nombre : "))
n3 = float(input("Troisième nombre : "))

tries = sorted([n1, n2, n3])
mediane = tries[1]

if mediane.is_integer():
    mediane = int(mediane)

print("Médiane des trois nombres :")
print(mediane)


# exo6 : Températures
print("\n--- exo6 : Températures ---")
saisie = input("Température à convertir (ex. 45F, 102C) : ").strip()
unite = saisie[-1].upper()
valeur = float(saisie[:-1])

if unite == "F":
    celsius = (valeur - 32) * 5 / 9
    print(f"La température en Celsius est de {celsius:g} degrés.")
elif unite == "C":
    fahrenheit = valeur * 9 / 5 + 32
    print(f"La température en Fahrenheit est de {fahrenheit:g} degrés.")
else:
    print("Unité non reconnue. Utilisez 'C' ou 'F'.")


# exo7 : Lettres et chiffres
print("\n--- exo7 : Lettres et chiffres ---")
chaine = input("Saisissez une chaîne : ")
lettres = 0
chiffres = 0

for char in chaine:
    if char.isalpha():
        lettres += 1
    elif char.isdigit():
        chiffres += 1

print(f"Lettres {lettres}")
print(f"Chiffres {chiffres}")


# exo8 : Tous différents
print("\n--- exo8 : Tous différents ---")
def tous_differents(nombres):
    return len(set(nombres)) == len(nombres)


print(tous_differents([1, 5, 7, 9]))
print(tous_differents([2, 4, 5, 5, 7, 9]))