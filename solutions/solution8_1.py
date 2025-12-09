import numpy as np
from scipy.spatial.distance import pdist

def read_input():
	return np.loadtxt("../inputs/input_8.txt", delimiter=',', dtype=int)

def find_box_in_circuits(x, circuits):
	"""returns the circuit a box is already in, or None if the box is not already
	in a circuit"""
	for circuit in circuits:
		if x in circuit:
			return circuits.index(circuit)
	return None

def main(n_connections):
	points = read_input()
	m = points.shape[0]
	dist_mat = pdist(points)

	# construct a key to the distance matrix index
	dist_mat_key = np.zeros([len(dist_mat), 2], dtype=int)
	for j in range(m):
		for i in range(j):
			dist_mat_key[m * i + j - ((i + 2) * (i + 1)) // 2] = np.array([i,j])
	
	# order by distances
	distance_sort_idx = np.argsort(dist_mat)

	# empty array of circuits
	circuits = []
	for k in range(n_connections):
		i, j = dist_mat_key[distance_sort_idx[k]]
		i_loc = find_box_in_circuits(i, circuits)
		j_loc = find_box_in_circuits(j, circuits)

		# if neither are already assigned, make a new circuit
		if (i_loc == None) and (j_loc == None): 
			circuits.append([i,j])
		# if i is in a list and j is not, add j
		elif (i_loc != None) and (j_loc == None):
			circuits[i_loc].append(j)
		# if j is in a list and i is not, add i
		elif (i_loc == None) and (j_loc != None):
			circuits[j_loc].append(i)
		# if both already exist, we need to concatenate the circuits
		elif i_loc != j_loc:
			for idx in circuits[j_loc]:
				circuits[i_loc].append(idx) # add second circuit to new circuit
			new_circuits = [circuit for circuit in circuits if circuit != circuits[j_loc]]
			circuits = new_circuits

	circuit_sizes = np.zeros(len(circuits))
	for i in range(len(circuits)):
		circuit_sizes[i] = len(circuits[i])

	print(np.prod(np.sort(circuit_sizes)[-3:]))

main(1000)