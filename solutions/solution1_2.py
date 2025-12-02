import numpy as np

def read_input():
	input_strings = np.loadtxt("../inputs/input_1.txt", dtype='str')
	commands = np.empty(len(input_strings), dtype=int)

	for i, command in enumerate(input_strings):
		command = command.replace('L', '-')
		command = command.replace('R', '')
		commands[i] = int(command)
	return commands

def main():

	zero_counter = 0

	dial = np.arange(100)
	dial = np.roll(dial, 50)
	
	commands = read_input()
	#commands = np.array([-68, -30, 48, -5, 60, -55, -1, -99, 14, -82])

	for command in commands:
		for j in np.arange(np.abs(command), dtype=int)+1:
			dial = np.roll(dial, -np.sign(command))
			
			if dial[0] == 0:
				zero_counter += 1

	print(zero_counter)

main()
