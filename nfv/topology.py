import networkx as nx
from typing import Dict, Any

class NFVTopology:
    """
    Represents the NFV infrastructure graph G = (V, E) with
    server and switch nodes and bandwidth/CPU capacities.
    """

    def __init__(self, topo_config: Dict[str, Any]):
        self.graph = nx.Graph()
        self._build_from_config(topo_config)

    def _build_from_config(self, topo_config: Dict[str, Any]) -> None:
        for node in topo_config["nodes"]:
            self.graph.add_node(
                node["id"],
                type=node["type"],            # "server" or "switch"
                cpu=node.get("cpu", 0.0),
                memory=node.get("memory", 0.0),
                storage=node.get("storage", 0.0),
            )

        for link in topo_config["links"]:
            self.graph.add_edge(
                link["u"],
                link["v"],
                bw=link["bandwidth"],
                delay=link.get("delay", 0.0),
                buffer=link.get("buffer", 0.0),
            )

    def servers(self):
        return [n for n, d in self.graph.nodes(data=True) if d["type"] == "server"]

    def switches(self):
        return [n for n, d in self.graph.nodes(data=True) if d["type"] == "switch"]

    def get_capacity(self, node_id: str) -> float:
        return self.graph.nodes[node_id]["cpu"]

    def get_bandwidth(self, u: str, v: str) -> float:
        return self.graph.edges[u, v]["bw"]
