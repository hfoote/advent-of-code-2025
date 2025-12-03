import numpy as np
import textwrap

def read_input():
	with open("../inputs/input_2.txt", "r") as f:
		input_strings = f.readlines()[0].split(",")
	return input_strings

def get_range(id):
	ids_as_ints = np.array(id.split('-'), dtype=int)
	return np.arange(ids_as_ints[0], ids_as_ints[1]+1).astype(str)

def make_mask(strings):
	half_lengths = np.array([(len(string) // 2) for string in strings], dtype=int)
	mask = np.array([False]*len(strings))

	for i, string in enumerate(strings):
		for seq_length in np.arange(half_lengths[i])+1:
			chunks = np.array(textwrap.wrap(string, seq_length))
			invalid = np.all(chunks == chunks[0])
			if invalid:
				mask[i] = True
				continue
	
	return mask

def main():
	input = read_input()
	counter = 0

	for bounds in input:
		numbers = get_range(bounds)
		invalid_mask = make_mask(numbers)
		invalid_ids = numbers[invalid_mask].astype(int)
		counter += np.sum(invalid_ids)

	print(counter)

main()
	