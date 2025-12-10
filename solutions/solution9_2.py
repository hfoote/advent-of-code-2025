import numpy as np
from shapely.geometry import Polygon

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
	poly = Polygon(pos)
	area_mat = construct_area_matrix(pos)

	N = pos.shape[0]
	
	areas_sorted = np.dstack(np.unravel_index(np.argsort(area_mat.ravel()), area_mat.shape))[0]

	for i, j in np.flip(areas_sorted, axis=0):
		
		corner1 = pos[i]
		corner3 = pos[j]
		corner2 = np.array([pos[i,0], pos[j,1]])
		corner4 = np.array([pos[j,0], pos[i,1]])

		test_rectangle = Polygon(np.array([corner1, corner2, corner3, corner4]))

		if poly.contains(test_rectangle):
			print(area_mat[i,j])
			break

main()