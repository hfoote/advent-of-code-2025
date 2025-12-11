import functools

class graph:

	def __init__(self, input):
		'''Parses the input, storing a node and connection list, 
		as well as the source and destination nodes'''

		with open(input, "r") as f:
			nodelist = f.readlines()

		self.nodes = [line.split(':')[0] for line in nodelist]

		self.connections = [line.split(':')[1].strip().split(' ') for line in nodelist]
		
		# add an extra "out" node with no connections
		self.nodes.append("out")
		self.connections.append([])

	@functools.cache
	def dfs_count_all_paths(self, start, end):

		if start == end:
			return 1
		else:
			n_paths = 0
			for next_node in self.connections[self.nodes.index(start)]:
				n_paths += self.dfs_count_all_paths(next_node, end)
			
			return n_paths

if __name__ == "__main__":
	devices = graph("../inputs/input_11.txt")
	n_paths_1 = devices.dfs_count_all_paths("svr", "fft")
	n_paths_2 = devices.dfs_count_all_paths("fft", "dac")
	n_paths_3 = devices.dfs_count_all_paths("dac", "out")
	
	print(n_paths_1*n_paths_2*n_paths_3)