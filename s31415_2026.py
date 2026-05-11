import random
#Pobieranie i walidacja długości
def validate_positive_int(prompt: str,
                          min_val: int = 1,
                          max_val: int = 100_000) -> int:
    """Pobiera od użytkownika liczbę całkowitą z zakresu.
    W przypadku błędu powtarza pytanie."""
    while True:
        try:
            if 1 <= int(prompt) <= 100000:
                return int(prompt)
            print("Błąd: wartość musi być liczbą całkowitą z zakresu [1, 100000].")
            prompt = input("Podaj długość sekwencji: ")
        except ValueError:
            print("Błąd: wartość musi być liczbą całkowitą z zakresu [1, 100000].")
            prompt = input("Podaj długość sekwencji: ")

#Pobieranie i walidacja id
def get_valid_id():
    while True:
        seq_id = input("Podaj ID sekwencji:")
        if seq_id and not any(c.isspace() for c in seq_id):
            return seq_id
        print("Błąd: ID nie może być puste ani zawierać białych znaków. Spróbuj ponownie.")


def generate_sequence(length: int) -> str:
    """Zwraca losową sekwencję DNA o zadanej długości."""
    nucleotides = ['A', 'C', 'G', 'T']
    sequence = "".join(random.choices(nucleotides, k=length))
    return sequence

def calculate_stats(sequence: str) -> dict:
    """Zwraca słownik ze statystykami sekwencji.
    Klucze: "A", "C", "G", "T" (wartości float, %),
           "GC" (wartość float, %)."""
    nucleotides = ['A', 'C', 'G', 'T']
    stats = {}
    for letter in nucleotides:
        stats[letter] = sequence.count(letter)
    
    return stats

def insert_name(sequence: str, name: str) -> str:
    """Wstawia imię w losową pozycję sekwencji.
    Imię zapisane małymi literami."""
    if name and name[0].upper() in ['A', 'C', 'G', 'T']:
        final_text = sequence
    elif name:
        formatted_name = name.lower()
        insert_pos = random.randint(0, len(sequence))
        final_text = sequence[:insert_pos] + formatted_name + sequence[insert_pos:]
    else:
        final_text = sequence

    return final_text

def format_fasta(seq_id: str, description: str,
                 sequence: str, line_width: int = 80) -> str:
    """Zwraca sformatowany rekord FASTA jako string."""

    formated_fasta = f">{seq_id} {description}".strip() + "\n"


    for i in range(0, len(sequence), line_width):
        formated_fasta += sequence[i:i+80] + "\n"
    
    return formated_fasta


def main():
    #Pobieranie danych od użytkownika
    length = validate_positive_int(input("Podaj długość sekwencji: "))
    seq_id = get_valid_id()
    description = input("Podaj opis sekwencji:")
    name = input("Podaj imię:")

    #Generowanie sekwencji
    sequence = generate_sequence(length)

    stats = calculate_stats(sequence)
    #Wstawianie imienia
    name_sequence = insert_name(sequence, name)

    formated_fasta = format_fasta(seq_id, description, name_sequence)

    filename = f"{seq_id}.fasta"
    with open(filename, 'w', encoding='utf-8') as file:
        file.write(formated_fasta)

    print(f"Sekwencja zapisana do pliku: {filename}")

    print(f"Statystyki sekwencji (n={length}):")
    for key, value in stats.items():
        percent = (value / length) * 100
        print(f" {key}: {percent:.2f}%")
    
    gc_content = ((stats["G"] + stats["C"]) / length) * 100
    print(f"GC-content: {gc_content:.2f}%")



if __name__ == "__main__":
    main()