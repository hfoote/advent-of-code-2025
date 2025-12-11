from collections import deque

class graph:

	def __init__(self, input):
		'''Parses the input, storing a node and connection list, 
		as well as the source and destination nodes'''

		with open(input, "r") as f:
			nodelist = f.readlines()

		self.nodes = [line.split(':')[0] for line in nodelist]
		self.src = self.nodes.index("you")

		self.connections = [line.split(':')[1].strip().split(' ') for line in nodelist]
		
		# add an extra "out" node with no connections
		self.nodes.append("out")
		self.connections.append([])
		self.dst = self.nodes.index("out")

	def bfs_find_all_paths(self):
		valid_paths = []
		path = [self.nodes[self.src]]
		queue = deque([path.copy()])
		
		while queue:

			path = queue.popleft()
			last_node = path[-1]

			if last_node == self.nodes[self.dst]:
				valid_paths.append(path)

			for next_node in self.connections[self.nodes.index(last_node)]:
				
				if next_node not in path:
					new_path = path.copy()
					new_path.append(next_node)
					queue.append(new_path)
			
		return valid_paths

if __name__ == "__main__":
	devices = graph("../inputs/input_11.txt")
	paths = devices.bfs_find_all_paths()
	
	print(len(paths))