from Bio.SeqUtils import gc_fraction
def analyze_sequence_basics(dna_sequence):
    dna = dna_sequence.upper()
    counts = {base: dna.count(base) for base in "ATGC"}
    mrna = dna.replace("T", "U")
    rev_comp = dna.translate(str.maketrans("ATGC", "TACG"))[::-1]
    return counts, mrna, rev_comp

def predict_rabbit_population(months, litter_size, lifespan=None):
    if lifespan:
        # Mortal population logic
        population = [0] * lifespan
        population[0] = 1
        for _ in range(2, months + 1):
            newborns = sum(population[1:])
            population = [newborns] + population[:-1]
        return sum(population)
    else:
        # Standard Fibonacci growth logic
        if months in: return 1
        prev_2, prev_1 = 1, 1
        for _ in range(3, months + 1):
            current = prev_1 + (litter_size * prev_2)
            prev_2, prev_1 = prev_1, current
        return current

def calculate_mendelian_probability(k, m, n):
    total_organisms = k + m + n
    total_pairs = total_organisms * (total_organisms - 1)
    
    # Calculate total probability of purely recessive outcomes
    recessive_pairs = (m * (m - 1) * 0.25) + (m * n * 1.0) + (n * (n - 1))
    dominant_prob = (total_pairs - recessive_pairs) / total_pairs
    return round(dominant_prob, 5)
    print(f"Dominant Allele Probability (15k, 28m, 21n): {calculate_mendelian_probability(15, 28, 21)}")
