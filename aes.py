from cryptography.fernet import Fernet

def create_test_file(filename):
    """Tworzy plik tekstowy z przykładową wiadomością."""
    with open(filename, "w", encoding="utf-8") as file:
        file.write("wiadmosc do zaszyfrowania")
    print(f"Utworzono plik testowy: '{filename}'")

def generate_key():
    """Generuje klucz szyfrujący i zapisuje go do pliku."""
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)
    print("Wygenerowano nowy klucz: 'secret.key'")

def encrypt_file(filename):
    """Szyfruje wskazany plik algorytmem z rodziny AES."""
    with open("secret.key", "rb") as key_file:
        key = key_file.read()

    f = Fernet(key)

    with open(filename, "rb") as file:
        file_data = file.read()

    encrypted_data = f.encrypt(file_data)

    with open(filename + ".aes", "wb") as file:
        file.write(encrypted_data)
    print(f"Plik '{filename}' został zaszyfrowany i zapisany jako '{filename}.aes'!")

if __name__ == "__main__":
    nazwa_pliku = "wiadomosc.txt"
    
    create_test_file(nazwa_pliku) 
    generate_key()              
    encrypt_file(nazwa_pliku)     #