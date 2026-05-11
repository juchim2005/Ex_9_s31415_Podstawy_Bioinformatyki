import random
def validate_positive_int(prompt: str,
                          min_val: int = 1,
                          max_val: int = 100_000) -> int:
    """Pobiera od użytkownika liczbę całkowitą z zakresu.
    W przypadku błędu powtarza pytanie."""
    while True:
        user_input = input(prompt)
        try:
            val = int(user_input)
            if min_val <= val <= max_val:
                return val
            print(f"Błąd: wartość musi być liczbą całkowitą z zakresu [{min_val}, {max_val}].")
        except ValueError:
            print(f"Błąd: wartość musi być liczbą całkowitą z zakresu [{min_val}, {max_val}].")

def generate_sequence(length: int) -> str:
    """Zwraca losową sekwencję DNA o zadanej długości."""
    nucleotides = ['A', 'C', 'G', 'T']
    return "".join(random.choices(nucleotides, k=length))

def calculate_stats(sequence: str) -> dict:
    """Zwraca słownik ze statystykami sekwencji.
    Klucze: "A", "C", "G", "T" (wartości float, %),
           "GC" (wartość float, %)."""
    length = len(sequence)
    stats = {}
    if length == 0:
        return {"A": 0.0, "C": 0.0, "G": 0.0, "T": 0.0, "GC": 0.0}
        
    for letter in ['A', 'C', 'G', 'T']:
        stats[letter] = (sequence.count(letter) / length) * 100
        
    stats["GC"] = stats["G"] + stats["C"]
    return stats

def insert_name(sequence: str, name: str) -> str:
    """Wstawia imię w losową pozycję sekwencji.
    Imię zapisane małymi literami."""
    if not name:
        return sequence
    formatted_name = name.lower()
    insert_pos = random.randint(0, len(sequence))
    return sequence[:insert_pos] + formatted_name + sequence[insert_pos:]

def format_fasta(seq_id: str, description: str,
                 sequence: str, line_width: int = 80) -> str:
    """Zwraca sformatowany rekord FASTA jako string."""
    desc_part = f" {description}" if description else ""
    formated_fasta = f">{seq_id}{desc_part}\n"
    
    for i in range(0, len(sequence), line_width):
        formated_fasta += sequence[i:i+line_width] + "\n"
        
    return formated_fasta


def get_valid_id(prompt: str) -> str:
    """Waliduje ID (nie może być puste ani zawierać białych znaków)."""
    while True:
        seq_id = input(prompt)
        if seq_id and not any(c.isspace() for c in seq_id):
            return seq_id
        print("Błąd: ID nie może być puste ani zawierać białych znaków.")

def get_custom_nucleotide_weights() -> list:
    """Pobiera i waliduje procentowy udział nukleotydów."""
    print("\n[Dodatek] Konfiguracja udziału nukleotydów:")
    while True:
        try:
            a = float(input(" Udział A (%): "))
            c = float(input(" Udział C (%): "))
            g = float(input(" Udział G (%): "))
            t = float(input(" Udział T (%): "))
            if a + c + g + t == 100.0:
                return [a, c, g, t]
            print("Błąd: Suma udziałów musi wynosić 100%. Spróbuj ponownie.")
        except ValueError:
            print("Błąd: Proszę podać poprawne wartości liczbowe.")

def generate_custom_sequence(length: int, weights: list) -> str:
    """Generuje sekwencję z niestandardowym rozkładem prawdopodobieństwa."""
    nucleotides = ['A', 'C', 'G', 'T']
    return "".join(random.choices(nucleotides, weights=weights, k=length))

def get_complementary_sequence(sequence: str) -> str:
    """Zwraca nić komplementarną (A<->T, C<->G). Zostawia małe litery imienia bez zmian."""
    translation_table = str.maketrans('ACGT', 'TGCA')
    return sequence.translate(translation_table)

def get_reverse_complementary_sequence(sequence: str) -> str:
    """Zwraca nić odwrotnie komplementarną (czytaną od tyłu)."""
    return get_complementary_sequence(sequence)[::-1]

def find_motif_positions(sequence: str, motif: str) -> list:
    """Wyszukuje motyw i zwraca listę pozycji (indeksowanie od 1)."""
    if not motif:
        return []
    
    positions = []
    seq_upper = sequence.upper()
    motif_upper = motif.upper()
    
    for i in range(len(seq_upper) - len(motif_upper) + 1):
        if seq_upper[i:i+len(motif_upper)] == motif_upper:
            positions.append(i + 1)
            
    return positions



def main():
    length = validate_positive_int("Podaj długość sekwencji: ")
    seq_id = get_valid_id("Podaj ID sekwencji: ")
    description = input("Podaj opis sekwencji: ")
    name = input("Podaj imię: ")
    raw_sequence = generate_sequence(length)
    stats = calculate_stats(raw_sequence) 
    final_sequence = insert_name(raw_sequence, name)

    filename = f"{seq_id}.fasta"
    with open(filename, 'w', encoding='utf-8') as file:
        file.write(format_fasta(seq_id, description, final_sequence))

    print(f"\nSekwencja zapisana do pliku: {filename}\n")
    print(f"Statystyki sekwencji (n={length}):")
    print(f"  A: {stats['A']:.2f}%")
    print(f"  C: {stats['C']:.2f}%")
    print(f"  G: {stats['G']:.2f}%")
    print(f"  T: {stats['T']:.2f}%")
    print(f"  GC-content: {stats['GC']:.2f}%")


    print("\n" + "="*50)
    print(" URUCHAMIANIE FUNKCJONALNOŚCI DODATKOWYCH (BATCH MODE)")
    print("="*50)
    
    batch_count = validate_positive_int("Podaj liczbę sekwencji do wygenerowania w pętli: ")
    weights = get_custom_nucleotide_weights()
    motif = input("\n[Dodatek] Podaj motyw do wyszukania (np. ATG, Enter aby pominąć): ")
    
    multi_filename = "multi_FASTA.fasta"
    
    with open(multi_filename, 'w', encoding='utf-8') as file:
        for i in range(1, batch_count + 1):
            batch_id = f"Seq_{i:03d}"
            
            b_raw_seq = generate_custom_sequence(length, weights)
            b_final_seq = insert_name(b_raw_seq, name)
            
            b_comp_seq = get_complementary_sequence(b_final_seq)
            b_rev_comp_seq = get_reverse_complementary_sequence(b_final_seq)
            
            file.write(format_fasta(batch_id, description, b_final_seq))
            file.write(format_fasta(f"{batch_id}_comp", f"{description} (complementary)", b_comp_seq))
            file.write(format_fasta(f"{batch_id}_revcomp", f"{description} (reverse comp)", b_rev_comp_seq))
            
            if motif:
                positions = find_motif_positions(b_final_seq, motif)
                if positions:
                    print(f"Sekwencja {batch_id}: Znalazłem motyw '{motif}' na pozycjach: {positions}")

    print(f"\nZakończono tryb Batch! Wygenerowano {batch_count} zestawów sekwencji (podstawowa, komplementarna, odwrotna).")
    print(f"Wyniki zapisano do pliku: {multi_filename}")

if __name__ == "__main__":
    main()