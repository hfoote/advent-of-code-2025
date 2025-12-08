import numpy as np

def read_input():
	rows = np.loadtxt("../inputs/input_7.txt", dtype=str)
	return np.array([list(row) for row in rows])

def main():
	manifold = read_input()
	n_beams = np.zeros(manifold.shape[1], dtype=int)
	n_beams_prev = np.zeros(manifold.shape[1], dtype=int)

	for i in range(manifold.shape[0]):
		if i == 0:
			# set the emitter mask
			emitter_mask = manifold[i] == 'S'
			n_beams[emitter_mask] = 1
		else:
			n_beams_prev = n_beams
			# find splitters on this line
			splitter_mask = manifold[i] == '^'
			# find beams on the previous line, these should extend from existing
			# beams or come from emitters
			beam_mask = ((manifold[i-1] == '|') | emitter_mask)
			# beam is split where they encounter splitters
			split_mask = beam_mask & splitter_mask

			# perform the split
			split_idx = np.where(split_mask)[0]
			new_split_mask = np.array([False]*len(manifold[i]))
			new_split_mask[split_idx-1] = True
			new_split_mask[split_idx+1] = True
			
			# propagating beams
			prop_mask = (beam_mask & ~splitter_mask)

			# free beams should keep going as well
			emitter_mask = new_split_mask | prop_mask

			# calculate number of beams
			n_beams = np.zeros(manifold.shape[1])
			n_beams[prop_mask] = n_beams_prev[prop_mask]
			n_beams[split_idx-1] += n_beams_prev[split_mask]
			n_beams[split_idx+1] += n_beams_prev[split_mask]

		# propagate the beams
		manifold[i,emitter_mask] = '|'
	
	print(np.sum(n_beams))
		

main()