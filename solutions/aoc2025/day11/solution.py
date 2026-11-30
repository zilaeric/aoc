from __future__ import annotations

from main import SolutionTemplate


class Device:
    def __init__(self, id: str):
        self.id = id
        self.outputs = []
        self.paths = None
        
    def add_outputs(self, outputs: list[Device]):
        """
        Add all device's output devices
        
        :param outputs: List of output devices
        :type outputs: list[Device]
        """
        self.outputs = outputs

    def __str__(self) -> str:
        return f"{self.id}: {','.join([device.id for device in self.outputs])}"


class Tree:
    def __init__(self, devices: dict[str, Device]):
        self.devices = devices

    def search(self, start: str, end: str, stop: str=None) -> int:
        """
        Initialize search from start node to an end node while preventing passes through
        a stop node.
        
        :param start: Identifier of the start node
        :type start: str
        :param end: Identifier of the end node
        :type end: str
        :param stop: Identifier of the blocking node that cannot be passed
        :type stop: str
        :return: Total number of possible paths between start node and end node
        :rtype: int
        """
        # Reset cache of possible paths leading from a given node
        for id in self.devices:
            self.devices[id].paths = None

        return self.dfs(self.devices[start], end, [stop])

    def dfs(self, node: Device, end: str, passed: list[str]) -> int:
        """
        Perform depth-first search while caching solutions per node.
        
        :param node: Currently visited node
        :type node: Device
        :param end: Identifier of the end node
        :type end: str
        :param passed: List of all nodes that have been passed to prevent cycles
        :type passed: list[str]
        :return: Number of possible paths from the current node to the end node
        :rtype: int
        """
        if node.id == end:
            # If the end node was reached, stop recursion
            return 1
        elif node.paths is not None:
            # If there is a cache hit, return value from cache instead
            return node.paths
        elif node.id in passed:
            # If there is a cycle, stop recursion
            return 0
        else:        
            # Recursively search through all output devices of the current device    
            total = 0
            for output in node.outputs:
                total += self.dfs(output, end, passed+[node.id])
            
            # Save output in cache
            node.paths = total

            return total


class Solution(SolutionTemplate):
    def __init__(self, args):
        super().__init__(args)
        self.solution = 0

    def input(self, filename):
        with open(filename) as file:
            input = file.read().rstrip()

        if self.part == 1:
            self.solve(input, 'you')
        elif self.part == 2:
            self.solve(input, 'svr')
        
        print(f"{filename}: The total number of paths from `you` to `out` is {self.solution}.")

        return self.solution
    
    def solve(self, input: str, root: str):
        """
        Find the number of possible paths for devices in `input` starting from `root`.
        
        :param input: String containing one device and its output devices per line
        :type input: str
        :param root: Identifier of the starting device in the network
        :type root: str
        """
        # Create devices
        devices_str = input.split('\n')
        devices = {i[:i.find(':')]: Device(i[:i.find(':')]) for i in devices_str}
        devices['out'] = Device('out')

        # Add outputs to all devices
        for i in range(len(devices_str)):
            device_id = devices_str[i][:devices_str[i].find(':')]
            device_outputs = devices_str[i][devices_str[i].find(':')+2:].split(' ')
            devices[device_id].add_outputs([devices[out] for out in device_outputs])

        try:
            # Create tree and perform depth-first search
            tree = Tree(devices)

            if root == 'you':
                self.solution = tree.search('you', 'out')
            elif root == 'svr':
                # Find all possible subpaths from 'fft' to 'dac'
                svr_fft = tree.search('svr', 'fft', stop='dac')
                fft_dac = tree.search('fft', 'dac')
                dac_out = tree.search('dac', 'out')

                # Find all possible subpaths from 'dac' to 'fft'
                svr_dac = tree.search('svr', 'dac', stop='fft')
                dac_fft = tree.search('dac', 'fft')
                fft_out = tree.search('fft', 'out')

                if self.loglevel > 0:
                    print(f"svr_fft: {svr_fft}")
                    print(f"fft_dac: {fft_dac}")
                    print(f"dac_out: {dac_out}")

                    print(f"svr_dac: {svr_dac}")
                    print(f"dac_fft: {dac_fft}")
                    print(f"fft_out: {fft_out}")

                # Calculate the total number of possible paths
                self.solution = svr_fft*fft_dac*dac_out + svr_dac*dac_fft*fft_out
        except:
            # Return -1 if input designed only for the other puzzle part
            self.solution = -1
