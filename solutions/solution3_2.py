import numpy as np

def read_input():
	banks = np.loadtxt("../inputs/input_3.txt", dtype=str)
	return np.array([list(bank) for bank in banks], dtype=int).tolist()

def find_max_nth_digit(banks, n):
	if n > 0:
		max_digit_idx = [np.argmax(banks[i][:-n]) for i in range(len(banks))]
		max_digits = [banks[i][max_digit_idx[i]] for i in range(len(banks))]
		leftovers = [banks[i][(max_digit_idx[i]+1):] for i in range(len(banks))]
		return max_digits, leftovers
	
	return [max(banks[i]) for i in range(len(banks))], np.full(len(banks), np.nan)

def main():
	banks = read_input()

	n_batteries = 12
	n_digits = np.flip(np.arange(n_batteries))
	max_digits = np.zeros([len(banks), n_batteries], dtype=int)
	
	for n in n_digits:
		max_digits[:,-(n+1)], banks = find_max_nth_digit(banks, n)

	print(np.sum((10**n_digits) * max_digits[:]))

main()
