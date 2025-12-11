import numpy as np
from pulp import LpProblem, LpMinimize, LpVariable, LpInteger, value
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
	joltages_parsed = np.array(joltages.replace('{', '').replace('}', '').split(','), dtype=int)

	button_mat = np.zeros([len(joltages_parsed), len(buttons_parsed)])
	for i in range(button_mat.shape[1]):
		button_mat[buttons_parsed[i], i] = 1

	return lights_parsed, button_mat, joltages_parsed

def press_buttons(N_joltages, buttons):
	test_joltage = np.zeros(N_joltages, dtype=int)
	if len(buttons) > 1:
		buttons_flattened = np.concatenate(buttons).ravel()
	else:
		buttons_flattened = buttons
	pressed, n_times = np.unique(buttons_flattened, return_counts=True)

	test_joltage[pressed] = n_times
	return test_joltage

def main():
	light_diagrams, button_diagrams, joltages = read_input()

	total_presses = 0 
	for i in range(len(light_diagrams)):
		lights, buttons, joltage = parse_instruction(light_diagrams[i], button_diagrams[i], joltages[i])

		# solve with pulp
		# create the minimization problem
		prob = LpProblem("Joltage_Config", LpMinimize)

		# create a variable for each button
		vars = np.array([LpVariable(f"N_press_{j}", 0, None, LpInteger) for j in range(buttons.shape[1])])

		# create the objective function (sum of presses)
		prob += np.sum(vars)

		# create the constraints (sum of presses equals)
		for k in range(buttons.shape[0]):
			prob += np.sum(buttons[k] * vars) == joltage[k]

		# solve
		status = prob.solve()

		# add value of the objective function
		total_presses += value(prob.objective)
	
	print(total_presses)

main()