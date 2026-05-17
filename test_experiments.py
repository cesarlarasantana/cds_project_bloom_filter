
"""
Script for evaluating Bloom Filter performance.
"""
import time
import random
import string
from bloom_function import create_bloom_filter, insert, is_present

def generate_data(data_type, count):
    """
    Generates DNA or Natural Language random strings.
    """
    chars = "ACTG" if data_type == 'dna' else string.ascii_letters
    return ["".join(random.choices(chars, k = 20)) for _ in range(count)]

def data_types():
    """
    Compares how the filter handles DNA vs. Natural Language.
    """
    print("Running Data Type Evaluation...")
    expected_number = 10000
    false_positive_rate = 0.01

    for type in ['words', 'dna']:
        state = create_bloom_filter(expected_number, false_positive_rate)
        data = generate_data(type, expected_number)
        for item in data:
            insert(state, item)

        test_data = generate_data(type, 1000)
        false_positives = sum(1 for item in test_data if is_present(state, item))
        print(f"Data Type: {type:5} ; False Positive Rate: {false_positives/1000:.4f}")

def run_experiment1():
    """
    Checks how the false positive rate changes as a function of the
    number of words inserted in the Bloom filter. Also checks if the
    number of words exceeds the expected number of words for which
    the Bloom filter was designed.
    """
    print("\n\nRunning Experiment for Overfills...")
    capacity = 5000
    state = create_bloom_filter(capacity, 0.01)

    for i in range(1, 5):
        array = generate_data('words', 5000)
        for word in array:
            state = insert(state, word)

        test = generate_data('dna', 1000)
        false_positives = sum(1 for x in test if is_present(state, x))
        print(f"Number of Items: {i*5000}\nFalse Positive Rate: {false_positives/1000:.4f}")

def run_experiment2():
    """
    Checks the compression rate of the Bloom filter as a function
    of the expected number of and the rate of false positives. 
    """
    print("\n\nRunning Experiment for Compression Rate...")
    item_count = 100000
    for error_rate in [0.1, 0.01, 0.001]:
        state = create_bloom_filter(item_count, error_rate)
        total_bit = item_count * 20 * 8
        ratio = total_bit / state.bit_count
        print(f"False Positive Rate: {error_rate}\nBits: {state.bit_count}\nCompression Ratio: {ratio:.2f}x")

def run_hpc_benchmark():
    """
    Measures time and space complexity of implementing the
    Bloom Filter.
    """
    print("\n\nRunning HPC Benchmark...")
    for scale in [10**4, 10**5, 10**6]:
        state = create_bloom_filter(scale, 0.01)
        data = generate_data('words', scale)
        start_time = time.perf_counter()
        for item in data:
            insert(state, item)
        end_time = time.perf_counter()
        print(f"Number of Items: {scale}\nProcess Time: {end_time - start_time:.4f}s")

if __name__ == "__main__":
    data_types()
    run_experiment1()
    run_experiment2()
    run_hpc_benchmark()
