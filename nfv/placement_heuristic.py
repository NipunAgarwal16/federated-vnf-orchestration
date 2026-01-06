from typing import Dict, Tuple
import networkx as nx

from .topology import NFVTopology
from .vnf_catalog import ServiceChain

class HeuristicPlacementSolver:
    """
    Adapted Best First Decreasing (A-BFD) heuristic for VNF placement
    with Dijkstra-based routing between placed VNFs.
    """

    def __init__(self, topology: NFVTopology):
        self.topology = topology

    def place_vnfs(self, service_chain: ServiceChain) -> Dict[str, str]:
        """
        Returns mapping VNF name -> server node using a greedy heuristic.
        """
        G = self.topology.graph
        servers = self.topology.servers()
        # Sort VNFs by CPU demand descending (Best First Decreasing)
        sorted_vnfs = sorted(service_chain.vnfs, key=lambda v: v.cpu_demand, reverse=True)

        remaining_cpu = {n: G.nodes[n]["cpu"] for n in servers}
        vnf_to_server: Dict[str, str] = {}

        for v in sorted_vnfs:
            # Choose the cheapest feasible server; you can define cost = 1/capacity etc.
            feasible_servers = [
                n for n in servers if remaining_cpu[n] >= v.cpu_demand
            ]
            if not feasible_servers:
                raise RuntimeError("No feasible server for VNF {}".format(v.name))
            # Simple cost heuristic: max remaining capacity
            best_server = max(feasible_servers, key=lambda n: remaining_cpu[n])
            vnf_to_server[v.name] = best_server
            remaining_cpu[best_server] -= v.cpu_demand

        return vnf_to_server

    def compute_routes(
        self,
        vnf_to_server: Dict[str, str],
        service_chain: ServiceChain,
    ) -> Dict[Tuple[str, str], str]:
        """
        For each consecutive VNF pair, compute shortest path between servers.
        Returns mapping (vnf_i, vnf_j) -> list of nodes (as str).
        """
        G = self.topology.graph
        routes = {}
        for i in range(len(service_chain.vnfs) - 1):
            v_i = service_chain.vnfs[i].name
            v_j = service_chain.vnfs[i + 1].name
            s_i = vnf_to_server[v_i]
            s_j = vnf_to_server[v_j]
            if s_i == s_j:
                routes[(v_i, v_j)] = [s_i]
            else:
                path = nx.shortest_path(G, source=s_i, target=s_j, weight="delay")
                routes[(v_i, v_j)] = path
        return routes
