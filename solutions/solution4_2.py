import numpy as np
import copy

def string_to_arr(x, pad=1):
	input_array = np.array(x.splitlines())
	N_in_row = len(input_array[1])

	char_array = np.full([len(input_array)+pad*2, N_in_row+pad*2], 'p', dtype=str)
	for i, line in enumerate(input_array):
		char_array[i+pad, pad:-pad] = np.array(list(line))
	
	return char_array

def check_adjacent_elements(i, j, map, map_checked, target='@'):
	adjacent_x = np.array([i-1, i, i+1])
	adjacent_y = np.array([j-1, j, j+1])
	xx, yy = np.meshgrid(adjacent_x, adjacent_y)
	rolls = np.where(map[xx, yy]==target)
	
	# number of rolls next to this one
	n_rolls = len(rolls[0]) - 1 # dont count the roll itself
	
	if n_rolls < 4:
		map_checked[i,j] = 'x'
	
	return map_checked


def main():
	with open('../inputs/input_4.txt', 'r') as f:
		input = f.read()

	n_rolls_total = 0
	n_rolls_this_iteration = True
	map = string_to_arr(input)

	while n_rolls_this_iteration:
		
		accessible = copy.deepcopy(map)
		roll_locs = np.where(map=='@')

		for loc in range(len(roll_locs[0])):
			accessible = check_adjacent_elements(roll_locs[0][loc], roll_locs[1][loc], map, accessible)
			n_rolls = np.where(accessible == 'x')
			n_rolls_this_iteration = len(n_rolls[0])

		n_rolls_total += n_rolls_this_iteration

		new_map = copy.deepcopy(accessible)
		new_map[np.where(new_map == 'x')] = '.'
		map = new_map 

	print(n_rolls_total)
main()