import numpy as np
from itertools import combinations_with_replacement
import ast

def read_input():
	with open("../inputs/input_10.txt", "r") as f:
		instructions = [line.split(" ") for line in f.readlines()]
		light_diagrams = [list(line[0])[1:-1] for line in instructions]
		buttons = [line[1:-1] for line in instructions]
		joltages = [line[-1].strip() for line in instructions]

	return light_diagrams, buttons, joltages

def parse_instruction(lights, buttons, joltages):
	lights_parsed = np.array([light.replace('.', '0').replace('#', '1') for light in lights], dtype=int)
	buttons_parsed = [np.atleast_1d(np.array(ast.literal_eval(button))) for button in buttons]
	joltages_parsed = np.array(list(joltages.replace('{', '').replace('}', '').replace(',', '')), dtype=int)

	return lights_parsed, buttons_parsed, joltages_parsed

def press_buttons(N_lights, buttons):
	test_lights = np.zeros(N_lights, dtype=int)
	if len(buttons) > 1:
		buttons_flattened = np.concatenate(buttons).ravel()
	else:
		buttons_flattened = buttons
	pressed, n_times = np.unique(buttons_flattened, return_counts=True)

	test_lights[pressed] = n_times % 2
	return test_lights

def main():
	light_diagrams, button_diagrams, joltages = read_input()

	total_presses = 0 
	for i in range(len(light_diagrams)):
		lights, buttons, joltage = parse_instruction(light_diagrams[i], button_diagrams[i], joltages[i])
		
		# try pressing only one button, then 2, etc
		found_valid_combo = False
		j = 1
		while not found_valid_combo:
			for combo in combinations_with_replacement(buttons, j):
				test_lights = press_buttons(len(lights), combo)
				
				if np.array_equal(test_lights, lights):
					found_valid_combo = True
					total_presses += j
					break
			# if none of these work, try pressing one more button
			j += 1

	print(total_presses)

main()