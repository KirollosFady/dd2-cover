import sys
from parser import parse

inputs, nodes, arrival, root = parse(sys.argv[2])
print(inputs, nodes, root)