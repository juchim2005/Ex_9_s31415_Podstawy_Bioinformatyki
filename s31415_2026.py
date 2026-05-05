import random
#Pobieranie i walidacja długości
def get_valid_length():
    while True:
        try:
            val = int(input("Podaj długość sekwencji (liczba całkowita 1 - 100 000): "))
            if 1 <= val <= 100000:
                return val
            print("Błąd: Wartość musi mieścić się w przedziale od 1 do 100 000. Spróbuj ponownie.")
        except ValueError:
            print("Błąd: To nie jest poprawna liczba całkowita. Spróbuj ponownie.")

#Pobieranie i walidacja id
def get_valid_id():
    while True:
        seq_id = input("Podaj ID sekwencji (nie może zawierać spacji ani innych białych znaków): ")
        if seq_id and not any(c.isspace() for c in seq_id):
            return seq_id
        print("Błąd: ID nie może być puste ani zawierać białych znaków. Spróbuj ponownie.")

def main():
    #Pobieranie danych od użytkownika
    length = get_valid_length()
    seq_id = get_valid_id()
    description = input("Podaj opis sekwencji, wciśnij Enter aby pominąć: ")
    user_name = input("Podaj swoje imię: ")

    #Generowanie sekwencji
    nucleotides = ['A', 'C', 'G', 'T']
    biological_sequence = "".join(random.choices(nucleotides, k=length))

    #Obliczanie statystyk
    count_A = biological_sequence.count('A')
    count_C = biological_sequence.count('C')
    count_G = biological_sequence.count('G')
    count_T = biological_sequence.count('T')

    pct_A = (count_A / length) * 100
    pct_C = (count_C / length) * 100
    pct_G = (count_G / length) * 100
    pct_T = (count_T / length) * 100
    gc_content = ((count_G + count_C) / length) * 100

    #Wstawianie imienia
    if user_name and user_name[0].upper() in ['A', 'C', 'G', 'T']:
        final_text = biological_sequence
    elif user_name:
        formatted_name = user_name.lower()
        insert_pos = random.randint(0, length)
        final_text = biological_sequence[:insert_pos] + formatted_name + biological_sequence[insert_pos:]
    else:
        final_text = biological_sequence

    #Zapis do pliku
    filename = f"{seq_id}.fasta"
    with open(filename, 'w', encoding='utf-8') as file:
        header = f">{seq_id} {description}".strip()
        file.write(header + "\n")
        
        for i in range(0, len(final_text), 80):
            file.write(final_text[i:i+80] + "\n")


    print("\n--- STATYSTYKI WYGENEROWANEJ SEKWENCJI ---")
    print(f"Zapisano w pliku   : {filename}")
    print(f"Długość (biol.)    : {length} bp")
    print(f"Udział A           : {pct_A:.2f}%")
    print(f"Udział C           : {pct_C:.2f}%")
    print(f"Udział G           : {pct_G:.2f}%")
    print(f"Udział T           : {pct_T:.2f}%")
    print(f"Zawartość GC       : {gc_content:.2f}%")

if __name__ == "__main__":
    main()