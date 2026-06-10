from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes

def create_test_file(filename):
    """Tworzy plik tekstowy z przykładową wiadomością."""
    with open(filename, "w", encoding="utf-8") as file:
        file.write("To jest dokument, ktory wymaga waznego podpisu cyfrowego.")
    print(f"Utworzono plik testowy: '{filename}'")

def generate_keys():
    """Generuje parę kluczy RSA (prywatny i publiczny)."""
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )
    return private_key

def sign_file(private_key, filename):
    """Podpisuje plik przy użyciu klucza prywatnego."""
    with open(filename, "rb") as file:
        file_data = file.read()

    signature = private_key.sign(
        file_data,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    with open(filename + ".sig", "wb") as sig_file:
        sig_file.write(signature)
    
    print(f"Podpis dla pliku '{filename}' wygenerowano i zapisano w '{filename}.sig'!")

if __name__ == "__main__":
    nazwa_pliku = "wiadomosc.txt"
    
    create_test_file(nazwa_pliku)        # Automatyczne generowanie pliku
    priv_key = generate_keys()           # Generowanie klucza
    sign_file(priv_key, nazwa_pliku)     # Podpisywanie pliku