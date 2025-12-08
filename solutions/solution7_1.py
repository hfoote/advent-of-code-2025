import numpy as np

def read_input():
	rows = np.loadtxt("../inputs/input_7.txt", dtype=str)
	return np.array([list(row) for row in rows])

def main():
	manifold = read_input()
	n_splits = 0

	for i in range(manifold.shape[0]):
		if i == 0:
			# set the emitter mask
			emitter_mask = manifold[i] == 'S'
		else:
			# find splitters on this line
			splitter_mask = manifold[i] == '^'
			# find beams on the previous line, these should extend from existing
			# beams or come from emitters
			beam_mask = ((manifold[i-1] == '|') | emitter_mask)
			# beam is split where they encounter splitters
			split_mask = beam_mask & splitter_mask
			n_splits += np.sum(split_mask)

			# perform the split
			split_idx = np.where(split_mask)[0]
			emitter_mask = np.array([False]*len(manifold[i]))
			emitter_mask[split_idx-1] = True
			emitter_mask[split_idx+1] = True

			# free beams should keep going as well
			emitter_mask = emitter_mask | (beam_mask & ~splitter_mask)
		
		# propagate the beams
		manifold[i,emitter_mask] = '|'

	print(n_splits)
main()