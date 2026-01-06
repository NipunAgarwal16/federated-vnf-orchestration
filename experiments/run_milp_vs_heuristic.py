from utils.config_loader import load_yaml_config
from nfv.topology import NFVTopology
from nfv.vnf_catalog import VNFCatalog, VNFType, ServiceChain
from nfv.placement_milp import MILPPlacementSolver
from nfv.placement_heuristic import HeuristicPlacementSolver
import pandas as pd
from pathlib import Path

def build_example_chain(catalog: VNFCatalog) -> ServiceChain:
    vnfs = [
        catalog.get("firewall"),
        catalog.get("ids"),
        catalog.get("proxy"),
    ]
    return ServiceChain(id="chain1", vnfs=vnfs, traffic_demand_mbps=100.0)

def main():
    topo_cfg = load_yaml_config("config/nfv_topology.yaml")
    topology = NFVTopology(topo_cfg)

    vnf_types = [
        VNFType("firewall", cpu_demand=2.0, memory_demand=1.0, storage_demand=1.0),
        VNFType("ids", cpu_demand=1.5, memory_demand=0.5, storage_demand=0.5),
        VNFType("proxy", cpu_demand=1.0, memory_demand=0.5, storage_demand=0.5),
    ]
    catalog = VNFCatalog(vnf_types)
    chain = build_example_chain(catalog)

    milp_solver = MILPPlacementSolver(topology)
    heuristic_solver = HeuristicPlacementSolver(topology)

    milp_placement, milp_flows = milp_solver.solve(chain)
    heuristic_placement = heuristic_solver.place_vnfs(chain)
    heuristic_routes = heuristic_solver.compute_routes(heuristic_placement, chain)

    # TODO: compute metrics such as total cost, average latency, link utilization
    results = [{
        "method": "MILP",
        "num_vnfs": len(chain.vnfs),
        # "cost": ...
    },{
        "method": "Heuristic",
        "num_vnfs": len(chain.vnfs),
        # "cost": ...
    }]

    out_path = Path("data/results/placement_metrics.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(results).to_csv(out_path, index=False)

if __name__ == "__main__":
    main()
