import hashlib

# Load the wordlist
def load_wordlist(filename):
    with open(filename, 'r') as file:
        return [line.strip() for line in file]

# Generate all possible combinations of three words
def generate_combinations(wordlist):
    combinations = []
    for word1 in wordlist:
        for word2 in wordlist:
            for word3 in wordlist:
                combinations.append(f"BCCTF{{{word1}_{word2}_{word3}}}")
    return combinations

# Crack the hash
def crack_hash(target_hash, combinations):
    for combination in combinations:
        # Hash the combination using SHA-256
        hashed_combination = hashlib.sha256(combination.encode()).hexdigest()
        if hashed_combination == target_hash:
            print(f"Password found: {combination}")
            return combination
    print("Password not found in the wordlist.")
    return None

# Main function
def main():
    wordlist_filename = "wordlist.lst"
    target_hash = "eb02e84ccdc45f873c633846efa027b4726a9552a7dad42927ec627e929a500d"

    # Load the wordlist
    wordlist = load_wordlist(wordlist_filename)

    # Generate all possible combinations
    combinations = generate_combinations(wordlist)

    # Crack the hash
    crack_hash(target_hash, combinations)

if __name__ == "__main__":
    main()
