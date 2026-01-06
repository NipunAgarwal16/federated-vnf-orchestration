from typing import Dict, Any, List, Tuple
import pulp

from .topology import NFVTopology
from .vnf_catalog import ServiceChain

class MILPPlacementSolver:
    """
    Mixed Integer Linear Programming formulation for joint
    VNF placement and routing for small-scale topologies.
    """

    def __init__(self, topology: NFVTopology):
        self.topology = topology

    def solve(
        self,
        service_chain: ServiceChain,
        link_cost_coeff: float = 1.0,
        server_cost_coeff: float = 1.0,
    ) -> Tuple[Dict[str, str], Dict[Tuple[str, str], float]]:
        """
        Returns:
          vnf_to_server: mapping VNF name -> server node
          flow_on_link: mapping (u, v) -> traffic amount
        """
        G = self.topology.graph
        servers = self.topology.servers()
        vnfs = [v.name for v in service_chain.vnfs]

        model = pulp.LpProblem("VNF_Placement_Routing", pulp.LpMinimize)

        # Binary placement variables x[vnf, server]
        x = pulp.LpVariable.dicts(
            "x", ((vnf, n) for vnf in vnfs for n in servers),
            lowBound=0, upBound=1, cat=pulp.LpBinary
        )

        # Continuous flow variables f[u, v]
        edges = list(G.edges())
        f = pulp.LpVariable.dicts(
            "f", ((u, v) for (u, v) in edges),
            lowBound=0, cat=pulp.LpContinuous
        )

        # Objective: simple example – sum of server and link activation cost
        server_cost = pulp.lpSum(
            server_cost_coeff * x[(vnf, n)]
            for vnf in vnfs for n in servers
        )
        link_cost = pulp.lpSum(
            link_cost_coeff * f[(u, v)] / G.edges[u, v]["bw"]
            for (u, v) in edges
        )
        model += server_cost + link_cost

        # Each VNF assigned to exactly one server
        for vnf in vnfs:
            model += pulp.lpSum(x[(vnf, n)] for n in servers) == 1

        # Server capacity constraints
        for n in servers:
            cpu_cap = G.nodes[n]["cpu"]
            model += pulp.lpSum(
                v.cpu_demand * x[(v.name, n)]
                for v in service_chain.vnfs
            ) <= cpu_cap

        # TODO: add flow conservation, link congestion, and non-splittable flow constraints
        # to more closely match your MILP in the paper.

        model.solve(pulp.PULP_CBC_CMD(msg=False))

        vnf_to_server = {}
        for vnf in vnfs:
            for n in servers:
                if x[(vnf, n)].varValue > 0.5:
                    vnf_to_server[vnf] = n
                    break

        flow_on_link = {}
        for (u, v) in edges:
            flow_on_link[(u, v)] = f[(u, v)].varValue or 0.0

        return vnf_to_server, flow_on_link
