import numpy as np
from polyomino.board import Rectangle
from polyomino.tileset import many
from polyomino.error import CoverWithWrongSize
from polyomino.constant import MONOMINO

def read_input():
	with open("../inputs/input_12.txt", "r") as f:
		all_strings = f.readlines()

	present_lines = [line.strip() for line in all_strings if 'x' not in line]
	area_lines = [line.strip() for line in all_strings if 'x' in line]

	n_presents = len(present_lines) // 5
	presents = []
	
	for i in range(n_presents):
		presents.append(present_lines[i*5:((i+1)*5-1)])

	areas = [np.array(area.split(':')[0].split('x'), dtype=int) for area in area_lines]
	present_list = [np.array(area.split(':')[1].split(' ')[1:], dtype=int) for area in area_lines]

	return presents, areas, present_list

def create_tile_set(presents):
	present_set = {}
	for present in presents:
		idx = present[0][0]
		map = np.array([list(line) for line in present[1:]])
		x, y = np.where(map == '#')
		present_set[idx] = list(zip(x, y))

	return present_set

if __name__ == '__main__':
	present_strs, areas, present_list = read_input()
	
	PRESENTS = create_tile_set(present_strs)
	
	n_good_trees = 0
	for i in range(len(areas)):
		print(f"Checking tree {i} of {len(areas)}")
		# define tree areas
		tree = Rectangle(areas[i][0], areas[i][1])

		# construct present set for this problem
		present_indices = np.where(present_list[i] != 0)[0]
		n_presents = present_list[i][present_indices]
		
		# check to see if we can fit the presents without tiling
		reduced_x = tree.x // 3
		reduced_y = tree.y // 3
		if (reduced_x*reduced_y) >= sum(n_presents):
			n_good_trees += 1
			continue

		# if we can't, we need to try a tiling solution
		# start with an optional list of any number of 1x1 tiles
		available_presents = many(MONOMINO)
		# and then add mandatory presents
		for j in range(len(present_indices)):
			available_presents = available_presents.and_repeated_exactly(n_presents[j], PRESENTS[str(present_indices[j])])

		# check to see if the total area is larger than the grid
		try:
			problem = tree.tile_with_set(available_presents.with_reflections())
		except CoverWithWrongSize:
			continue # total present area is too big

		# otherwise, we need to solve it
		solution = problem.solve()
		
		if solution is not None:
			n_good_trees += 1

	print(n_good_trees)
	