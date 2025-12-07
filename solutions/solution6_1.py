import numpy as np

def read_input():
	raw_input = np.loadtxt("../inputs/input_6.txt", dtype=str)
	
	problems = raw_input[:-1].T.astype(int)
	ops = raw_input[-1]

	return problems, ops

def main():

	problems, ops = read_input()

	total = 0

	for i, problem in enumerate(problems):
		if ops[i] == '+':
			total += np.sum(problem)
		if ops[i] == '*':
			total += np.prod(problem)

	print(total)

main()