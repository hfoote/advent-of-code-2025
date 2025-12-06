import numpy as np

def read_input():
	raw_input = np.loadtxt('../inputs/input_5.txt', dtype=str)
	id_range_mask = np.array(["-" in line for line in raw_input], dtype=bool)
	id_ranges = np.array([line.split('-') for line in raw_input[id_range_mask]], dtype=int)
	ids = raw_input[~id_range_mask].astype(int)
	return id_ranges, ids

def main():
	id_ranges, _ = read_input()

	sort_idx = np.argsort(id_ranges[:,0])
	sorted_ranges = id_ranges[sort_idx]
	
	combined_ranges = []
	i = 0
	working_range = sorted_ranges[i]

	while (i < (sorted_ranges.shape[0]-1)):
		no_gap = True
		while no_gap and (i < (sorted_ranges.shape[0]-1)):
			no_gap = sorted_ranges[i+1, 0] <= working_range[1]
			
			if no_gap:
				working_range[1] = np.max([sorted_ranges[i+1, 1], sorted_ranges[i, 1]])
			i += 1
			
		combined_ranges.append(working_range)
		working_range = sorted_ranges[i]

	num_good_ids = np.diff(np.array(combined_ranges), axis=1)+1
	print(np.sum(num_good_ids))

main()