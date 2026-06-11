# TEST 2 - PERFORMANCE

#0. Import Libraries

import time
import random
import string
#from bloom_function import create_bloom_filter, insert, is_present
import pandas as pd
import plotly.express as px
from plotly.subplots import make_subplots
import math
import mmh3
from bitarray import bitarray
from collections import namedtuple

#1. Definition of Randonmly Generated Strings

def generate_data(max_len_word: int, arg_count: int) -> list:
    """
    Generates a list of strings, making a combination of letters and numbers

    Input: Two arguments
        a) Maximum Length of a word
        b) Sample size of the list of string generated

    Output: List of words randomly generated

    """
    list_words = []
    
    for i in range(0, arg_count):
        arg_letter  = "".join(random.choices(string.ascii_letters, k= int(max_len_word/2)))
        arg_number  = "".join(random.choices(string.digits, k= int(max_len_word/2)))
        final_word = (arg_letter+arg_number)[0: int(random.uniform(1, 10))]
        
        list_words.append(final_word)
    
    return list_words

#2. Instanciating a BloomFilter with the same Function Defined in Program Development
## Source: Python Program - Section 4. Function Create_bloom_filter 

BloomFilterState = namedtuple('BloomFilterState', ['bit_count', 'hash_count', 'bit_array'])

#3. Create Bloom Filter Function for Test 2 Question 2

def create_bloom_filter_T2Q2(input_list: list, false_positive: float, arg_num_hash_f: int):
    """
    Input: The source list of words to be indexed.
    Output: New data structure (filter state) containing an empty bit array (all bits set to 0).
    """
    # Determine the number of items in list (n)
    item_count = len(input_list) 
    # Calculate Number of Bits Required to Maintain FPR (fpr) for n Words
    bit_count = math.ceil(-(item_count * math.log(false_positive)) / (math.log(2)**2))
    # Calculate Number of Hash Functions Required to Check Every Word
    hash_count = arg_num_hash_f
    # Create the bit array using the total bit count calculated above
    bit_array = bitarray(bit_count) 
    bit_array.setall(0)  # Set all bits in the array to 0
    
    # Return a BloomFilterState containing the metadata and the memory state
    return BloomFilterState(
        bit_count = bit_count,
        hash_count = hash_count,
        bit_array = bit_array)


#4. Hash Function Definition

def get_hashes(item, hash_count, bit_count):
    """
    Input: An item (word), hash count (an integer used to change the starting position of the hash), and the total bit count
    Output: A specific index position within the bit array
    """
    # Using a 'hash_count' allows one hash function to generate many different positions
    # The modulo (%) operation ensures the result is a valid index inside the bit array
    return [mmh3.hash(str(item), i) % bit_count for i in range(hash_count)]


#5. Insert String Function

def insert(filter_state, item):
    """
    Input: The filter state and the list of words to be added
    Output: The updated state with specific bits set to 1
    """
    # Get the list of all bit positions for this specific item (word)
    indices = get_hashes(item, filter_state.hash_count, filter_state.bit_count)
    # Loop through every bit (i) in the list of bit positions
    for i in indices:
        # Change all bits from 0 to 1
        filter_state.bit_array[i] = 1
    return filter_state # Return the updated state now containing the data


#6. Search String Function

def is_present(filter_state, item):
    """
    Input: The item (word) we want to check and the current filter state
    Output: Returns True if the word is likely in the set, False if it is not
    """
    # Generate the same list of bit positions used during insertion
    indices = get_hashes(item, filter_state.hash_count, filter_state.bit_count)
    # Using a loop, verify that every bit (i) in the list (indices) is 1
    # If we encounter even one 0, the item (word) was definitely not in the set
    # If the loop finishes without finding a 0, the item (word) is likely present
    return all(filter_state.bit_array[i] for i in indices)


#7. Data Frame of Test of Performance

df_test1_performance_T1_Q1 = pd.DataFrame({
    'iteration': pd.Series(dtype='int'),
    'BloomFilter_Size': pd.Series(dtype='float'),
    'insert_time': pd.Series(dtype='float'),
    'retrieve_time': pd.Series(dtype='float')
})

#8. Test for T1_Q1

## 8.1 Function for T1_Q1

def run_hpc_benchmark_T2_Q2():
    """
    Objective: Verify if there is an optimal number of Hash Functions in terms of Processing Time
    """

    df_test2_q2_performance_iter = pd.DataFrame({
        'iteration': pd.Series(dtype='int'),
        'BloomFilter_Size': pd.Series(dtype='float'),
        'Hash_funct_num': pd.Series(dtype='int'),
        'insert_time': pd.Series(dtype='float'),
        'retrieve_time': pd.Series(dtype='float')
    })
    
    iter_num = 1

    print("\n\nRunning HPC Benchmark...")

    list_num_hash_func = [1,2,5,10,20]

    for input_hash_n in list_num_hash_func:
        for scale in list(range(10000,1000000,10000)):
            input_bench_list = generate_data(10, scale)
            state = create_bloom_filter_T2Q2(input_bench_list, 0.01, input_hash_n)
            # Insert Time Measurement
            start_time_insert = time.perf_counter()
            for item in input_bench_list:
                insert(state, item)
            end_time_insert = time.perf_counter()
            delta_time_insert = end_time_insert - start_time_insert
            
            # Retrieve Time Measurement
            start_time_retrieve = time.perf_counter()
            for item in input_bench_list:
                is_present(state, item)
            end_time_retrieve = time.perf_counter()
            delta_time_retrieve = end_time_retrieve - start_time_retrieve

            new_iter_row = {'iteration': iter_num,
                            'BloomFilter_Size': scale,
                            'Hash_funct_num': input_hash_n,
                            'insert_time': delta_time_insert,
                            'retrieve_time': delta_time_retrieve 
                            }

            df_test2_q2_performance_iter = pd.concat([df_test2_q2_performance_iter, pd.DataFrame([new_iter_row])], ignore_index= True)

            iter_num += 1

    df_test2_q2_performance = df_test2_q2_performance_iter

    df_test2_q2_performance['delta_T1'] = df_test2_q2_performance['retrieve_time'].diff()
        #print(f"Number of Items: {scale}\nProcess Time: {end_time - start_time:.4f}s")
    print("\n\nTest finished.")
    return df_test2_q2_performance

df_t2_q2 = run_hpc_benchmark_T2_Q2()

## 8.2 Plots for T2_Q2

fig3 = px.line(data_frame= df_t2_q2, x= 'BloomFilter_Size',
               y= 'retrieve_time',
               color= 'Hash_funct_num',
               title = 'T1_Q2: Optimal K Hash Function Number')


# Update layout settings (like height or titles)
fig3.update_layout(height=800, width=1000, title_text="T2_Q2: Optimal K Hash Function Number")

fig3.write_image('Test2_Q2_HPC_shell.png', width=1200, height=800)
print("Plot successfully generated - Test2_Q1_HPC_shell.png")