import sys

from parser import parse
from mapper import map_area
from timing import map_delay
from draw import draw


def main():
    sys.setrecursionlimit(100000)    # deep trees need deep recursion
    command, path = sys.argv[1], sys.argv[2]
    inputs, nodes, arrival, root = parse(path)

    if command == "map":
        print(map_area(nodes, root))
    elif command == "delay":
        print(map_delay(nodes, root, arrival))
    elif command == "draw":
        print(draw(nodes, root, sys.argv[3]))
    else:
        sys.exit("unknown command: " + command)


if __name__ == "__main__":
    main()