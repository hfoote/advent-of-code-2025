import numpy as np

def read_input():
	raw_input = np.loadtxt('../inputs/input_5.txt', dtype=str)
	id_range_mask = np.array(["-" in line for line in raw_input], dtype=bool)
	id_ranges = np.array([line.split('-') for line in raw_input[id_range_mask]], dtype=int)
	ids = raw_input[~id_range_mask].astype(int)
	return id_ranges, ids

def main():
	id_ranges, ids = read_input()

	fresh_ids = np.array([False]*len(ids))

	for i, id in enumerate(ids):
		for id_range in id_ranges:
			if (id >= id_range[0]) and (id <= id_range[1]):
				fresh_ids[i] = True
				continue

	print(np.sum(fresh_ids))


main()