import sys

from graph import Graph
import networkx as nx

class PlanarDirectedGraph(Graph):
    def transform_hamiltonian_cycles(self):
        target_graph = BipartiteUndirectedGraph()
        in_nodes = {}
        out_nodes = {}
        for n_id, node in self.nodes.items():
            n_name = node.name
            in_node = target_graph.add_node(name=f"{n_name}-in")
            out_node = target_graph.add_node(name=f"{n_name}-out")
            helper_1 = target_graph.add_node(name=f"{n_name}-h1")
            helper_2 = target_graph.add_node(name=f"{n_name}-h2")
            target_graph.add_edge(in_node, helper_1)
            target_graph.add_edge(helper_1, helper_2)
            target_graph.add_edge(helper_2, out_node)
            target_graph.set_one.extend([in_node, helper_2])
            in_node.payload = "Red"
            helper_2.payload = "Red"
            target_graph.set_two.extend([out_node, helper_1])
            out_node.payload = "Blue"
            helper_1.payload = "Blue"
            in_nodes[n_name] = in_node
            out_nodes[n_name] = out_node

        for node in self.nodes.values():
            n_name = node.name
            out_node = out_nodes[n_name]
            for neighbor in node.out_edges:
                in_node = in_nodes[neighbor.name]
                target_graph.add_edge(out_node, in_node)

        return target_graph

class BipartiteUndirectedGraph(Graph):
    def __init__(self):
        super().__init__(directed=False)
        self.set_one = []
        self.set_two = []
    def add_edge(self, src, dst):
        super().add_edge(src, dst)
        super().add_edge(dst, src)
    def to_networkx(self):
        if self.directed:
            g = nx.DiGraph()
        else:
            g = nx.Graph()
        node_list = []
        for node in self.nodes.values():
            node_list.append((node.name, {"group" : node.payload}))
        g.add_nodes_from(node_list)
        for v in self.nodes.values():
            for e in v.out_edges:
                g.add_edge(str(v), str(e))
        return g

def transformation(input_path, output_root="output"):
    pdg = PlanarDirectedGraph(load_path=input_path)
    pdg_hc = pdg.find_hamiltonian_cycle()
    if pdg_hc == None:
        print("No hamiltonian cycle found in original graph")
    else:
        print(f"Original hamiltonian cycle found: {pdg_hc}")

    bug = pdg.transform_hamiltonian_cycles()
    bug_hc = bug.find_hamiltonian_cycle()
    if bug_hc == None:
        print("No hamiltonian cycle found in transformed graph")
    else:
        print(f"Transformed hamiltonian cycle found: {bug_hc}")

    with open(f"{output_root}.csv", mode="w+", encoding="utf-8") as f:
        f.write(bug.get_edge_list())
    bug.draw(save_to=f"{output_root}.png")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python transformation.py <input_path> <optional: output_root>")
        sys.exit(1)

    if len(sys.argv) > 2:
        output = sys.argv[2]
    else:
        output = "output"

    transformation(sys.argv[1], output)