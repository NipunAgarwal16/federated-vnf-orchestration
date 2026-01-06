from utils.config_loader import load_yaml_config
from nfv.topology import NFVTopology
from nfv.vnf_catalog import VNFCatalog, VNFType, ServiceChain
from nfv.placement_heuristic import HeuristicPlacementSolver
from federation.models import build_resource_prediction_model
from federation.client import FLClient
from federation.coordinator import FLCoordinator

import numpy as np

def dummy_data_loader():
    # Replace with real traffic/resource traces
    x = np.random.rand(512, 8)
    y = np.random.rand(512, 1)
    return x, y

def main():
    topo_cfg = load_yaml_config("config/nfv_topology.yaml")
    topology = NFVTopology(topo_cfg)

    vnf_types = [
        VNFType("firewall", 2.0, 1.0, 1.0),
        VNFType("ids", 1.5, 0.5, 0.5),
        VNFType("proxy", 1.0, 0.5, 0.5),
    ]
    catalog = VNFCatalog(vnf_types)
    chain = ServiceChain(id="chain1", vnfs=list(catalog.vnf_types.values()), traffic_demand_mbps=100.0)

    # Heuristic placement as initial policy
    heuristic = HeuristicPlacementSolver(topology)
    placement = heuristic.place_vnfs(chain)

    # Federated learning setup (e.g., one client per server)
    servers = topology.servers()
    clients = [
        FLClient(
            client_id=s,
            data_loader_fn=dummy_data_loader,
            model_fn=lambda: build_resource_prediction_model(input_dim=8),
        )
        for s in servers
    ]
    coord = FLCoordinator(clients, rounds=10)
    coord.train(local_epochs=1, batch_size=32)

if __name__ == "__main__":
    main()
