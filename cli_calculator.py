#CLI Python Calculator#

# This is just a calculator for addition [+], subtraction [-], multiplication [*] and division [/]. #

print("\n     CLI Python Calculator     ")

print()
angka1 = int(input("Masukan angka pertama: "))

print("\nmasukan operator (     + [tambah]       - [kurang]      * [kali]        / [bagi]       )")
operator = input("")

print()
angka2 = int(input("masukan angka kedua: "))


def tambah():
    print(angka1 + angka2)

def kurang():
    print(angka1 - angka2)

def kali():
    print(angka1 * angka2)

def bagi():
    print(int(angka1 / angka2))


if operator == "+":
    print()
    print("hasilnya adalah\n")
    tambah()
    print()

if operator == "-":
    print()
    print("hasilnya adalah\n")
    kurang()
    print()

if operator == "*":
    print()
    print("hasilnya adalah\n")
    kali()
    print()

if operator == "/":
    print()
    print("hasilnya adalah\n")
    bagi()
    print()

input("Tekan Enter untuk Keluar...")
input("Sekali Lagi...")

#Credit: God, TheGuyWhomadeIt, PC, VSCode, Keyboard, Mouse, Eyeglasses