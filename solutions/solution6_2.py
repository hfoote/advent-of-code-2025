import numpy as np

def read_input():
	with open("../inputs/input_6.txt", "r") as f:
		raw_input = f.readlines()

	array_input = np.array([list(line.rstrip('\n')) for line in raw_input])
	ops = array_input[-1][np.where(array_input[-1] != ' ')]
	
	problems = []
	array_input = array_input[:-1].T

	i = 0
	while i < array_input.shape[0]:
		problem = []
		while (not np.all(array_input[i] == ' ')):
			digits = ''
			for digit in array_input[i]:
				digits += digit.strip()
			problem.append(digits)
			i += 1
			if i >= array_input.shape[0]:
				break
		i += 1
		problems.append(problem)
	
	return problems, ops

def main():

	problems, ops = read_input()

	total = 0

	for i, problem in enumerate(problems):
		if ops[i] == '+':
			total += np.sum(np.array(problem, dtype=int))
		if ops[i] == '*':
			total += np.prod(np.array(problem, dtype=int))

	print(total)

main()