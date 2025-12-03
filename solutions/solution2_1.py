import numpy as np

def read_input():
	with open("../inputs/input_2.txt", "r") as f:
		input_strings = f.readlines()[0].split(",")
	return input_strings

def get_range(id):
	ids_as_ints = np.array(id.split('-'), dtype=int)
	return np.arange(ids_as_ints[0], ids_as_ints[1]+1).astype(str)

def halve_strings(strings):
	half_lengths = np.array([(len(string) // 2) for string in strings], dtype=int)
	split_strings = np.empty([2, len(strings)], dtype="S10")
	for i in range(len(strings)):
		split_strings[0, i] = strings[i][:half_lengths[i]]
		split_strings[1, i] = strings[i][half_lengths[i]:]
	return split_strings

def main():
	input = read_input()
	counter = 0

	for bounds in input:
		numbers = get_range(bounds)
		halfs = halve_strings(numbers)
		invalid_mask = halfs[0] == halfs[1]
		invalid_ids = numbers[invalid_mask].astype(int)
		counter += np.sum(invalid_ids)

	print(counter)

main()
	