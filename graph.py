
import math
import random
import string
from matplotlib import pyplot as plt
import networkx as nx


def generate_random_string(length=12):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))

class Node():
    def __init__(self, identifier, name, payload=None):
        self.out_edges = []
        self.in_edges = []
        self.__id = identifier
        self.name = name
        self.payload = payload
    def __repr__(self):
        return self.name
    def __str__(self):
        return self.name

class Graph():
    def __init__(self, load_path=None, directed=False):
        self.nodes = {}
        self.directed = directed
        if load_path != None:
            with open(load_path, mode="r") as f:
                lines = f.readlines()
            names = {}
            for line in lines:
                line_arr = line.replace("\n","").split(",")

                if len(line_arr) < 2: continue

                u = line_arr[0]
                v = line_arr[1]

                if u in names:
                    u_node = names[u]
                else:
                    u_node = self.add_node(u)
                    names[u] = u_node

                if v in names:
                    v_node = names[v]
                else:
                    v_node = self.add_node(v)
                    names[v] = v_node
                    

                self.add_edge(u_node, v_node)

    def add_node(self, name="Node", payload=None) -> Node:
        while True:
            identifier = generate_random_string(length=6)
            if identifier not in self.nodes.keys(): break
        node = Node(identifier=identifier, name=name, payload=payload)
        self.nodes[identifier] = node
        return node

    def add_edge(self, src, dst, force_duplicate=False):
        if type(src) == str:
            src_val = self.nodes[src]
        elif type(src) == Node:
            src_val = src
        else:
            raise TypeError

        if type(src) == str:
            dst_val = self.nodes[dst]
        elif type(src) == Node:
            dst_val = dst
        else:
            raise TypeError
        
        if force_duplicate or dst not in src.out_edges:
            src.out_edges.append(dst)
            dst.in_edges.append(src)

    def get_node_list(self) -> str:
        s = ""
        for n in self.nodes.values():
            s += f"{n}\n"
        return s

    def get_adjacency_list(self) -> str:
        s = ""
        for n in self.nodes:
            s += f"id={n}, name={self.nodes[n].name}, out_edges({len(self.nodes[n].out_edges)})={self.nodes[n].out_edges}, in_edges({len(self.nodes[n].in_edges)})={self.nodes[n].in_edges}\n"
        return s

    def topo_sort(self) -> list:
        return DFS(self).ordering

    def get_edge_list(self) -> str:
        s = ""
        for node in self.nodes.values():
            for edge in node.out_edges:
                s += f"{node.name},{edge.name}\n"
        return s

    def to_networkx(self):
        if self.directed:
            g = nx.DiGraph()
        else:
            g = nx.Graph()
        g.add_nodes_from([str(v) for v in self.nodes.values()])
        for v in self.nodes.values():
            for e in v.out_edges:
                g.add_edge(str(v), str(e))
        return g

    def draw(self, open=False, save_to=None):
        plt.clf()
        netx = self.to_networkx()
        k_val = 5 / math.sqrt(netx.number_of_nodes())
        # pos = nx.spring_layout(netx, k=k_val, iterations=150, seed=69)
        pos = nx.forceatlas2_layout(netx)
        plt.figure(figsize=(6,6))

        color_lookup = {"Red": "red", "Blue": "blue"}
        node_colors = [color_lookup[data["group"]] for _, data in netx.nodes(data=True)]
        nx.draw(
            netx,
            pos,
            with_labels=True,
            node_color=node_colors,
            edge_color="gray",
            node_size=1000,
            font_size=12,
            font_weight="bold",
        )
        if save_to != None:
            plt.savefig(save_to)
        
        if save_to == None or open:
            plt.draw()

    def find_hamiltonian_cycle(self):
        if not self.nodes:
            return None

        # Pick an arbitrary starting node object to prevent rotational duplicates
        start_node = next(iter(self.nodes.values()))
        total_nodes = len(self.nodes)

        path = [start_node]
        visited = {start_node}

        def backtrack(current_node):
            if len(path) == total_nodes:
                return any(edge == start_node for edge in current_node.out_edges)

            for neighbor in current_node.out_edges:

                if neighbor not in visited:
                    visited.add(neighbor)
                    path.append(neighbor)

                    if backtrack(neighbor):
                        return True

                    path.pop()
                    visited.remove(neighbor)
            return False

        if backtrack(start_node):
            return path + [start_node]
        return None

class DFS():
    def __init__(self, graph: Graph):
        self.graph = graph
        self.visited = {}
        self.ordering = []
        self.call_stack = {}
        self.cycle = False
        for n in graph.nodes:
            self.visited[n] = False
            self.call_stack[n] = False
        for n in graph.nodes:
            self.explore(n)
        if self.cycle == False:
            self.ordering.reverse()
        else:
            self.ordering = []
    def explore(self, node_id):
        if self.call_stack[node_id] == True:
            self.cycle = True
        if self.visited[node_id]:
            return
        self.call_stack[node_id] = True
        self.visited[node_id] = True
        for e in self.graph.nodes[node_id].out_edges:
            self.explore(repr(e))
        self.ordering.append(node_id)
        self.call_stack[node_id] = False