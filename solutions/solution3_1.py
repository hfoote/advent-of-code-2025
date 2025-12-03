import numpy as np

def read_input():
	banks = np.loadtxt("../inputs/input_3.txt", dtype=str)
	return np.array([list(bank) for bank in banks], dtype=int)

def main():
	banks = read_input()
	max_tens_idx = np.argmax(banks[:, :-1], axis=1)
	max_tens = banks[np.arange(banks.shape[0]), max_tens_idx]
	max_ones = np.array([np.max(banks[i, (max_tens_idx[i]+1):]) for i in np.arange(banks.shape[0])])

	print(np.sum(max_tens*10) + np.sum(max_ones))

main()
