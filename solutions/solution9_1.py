import numpy as np

def read_input():
	return np.loadtxt("../inputs/input_9.txt", delimiter=',', dtype=int)

def construct_area_matrix(pos):
	"""constucts the upper triangular matrix of areas
	whose opposing corners are given by the Nx2 array pos"""

	N = pos.shape[0]
	area_mat = np.zeros([N, N])
	for j in range(N):
		for i in range(j):
			dim1 = np.abs(pos[i, 0] - pos[j, 0]) + 1 
			dim2 = np.abs(pos[i, 1] - pos[j, 1]) + 1 
			area_mat[i, j] = dim1*dim2

	return area_mat

def main():
	pos = read_input()
	area_mat = construct_area_matrix(pos)
	print(np.max(area_mat))


main()