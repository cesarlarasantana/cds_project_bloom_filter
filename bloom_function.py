import math
import mmh3
from bitarray import bitarray
from collections import namedtuple

BloomFilterState = namedtuple('BloomFilterState', ['bit_count', 'hash_count', 'bit_array'])

def create_bloom_filter(input_list, false_positive):
    """
    Input: The source list of words to be indexed.
    Output: New data structure (filter state) containing an empty bit array (all bits set to 0).
    """
    # Determine the number of items in list (n)
    item_count = len(input_list) 
    # Calculate Number of Bits Required to Maintain FPR (fpr) for n Words
    bit_count = math.ceil(-(item_count * math.log(false_positive)) / (math.log(2)**2))
    # Calculate Number of Hash Functions Required to Check Every Word
    hash_count = math.ceil((bit_count / item_count) * math.log(2))
    # Create the bit array using the total bit count calculated above
    bit_array = bitarray(bit_count) 
    bit_array.setall(0)  # Set all bits in the array to 0
    
    # Return a BloomFilterState containing the metadata and the memory state
    return BloomFilterState(
        bit_count = bit_count,
        hash_count = hash_count,
        bit_array = bit_array)

def get_hashes(item: str, hash_count: int, bit_count: int) -> list:
    """
    Generates a list with the family of hash values using MurmurHash3.
    """
    return [mmh3.hash(str(item), i) % bit_count for i in range(hash_count)]

def insert(filter_state: BloomFilterState, item: str) -> BloomFilterState:
    """
    Inserts an item into the bit array and returns the updated state.
    """
    indices = get_hashes(item, filter_state.hash_count, filter_state.bit_count)
    for i in indices:
        filter_state.bit_array[i] = 1
    return filter_state

def is_present(filter_state: BloomFilterState, item: str) -> bool:
    """
    Checks if an item is in the filter. 
    Returns True (maybe) or False (definitely not).
    """
    indices = get_hashes(item, filter_state.hash_count, filter_state.bit_count)
    return all(filter_state.bit_array[i] for i in indices)
    
