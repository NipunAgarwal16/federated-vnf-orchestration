from dataclasses import dataclass
from typing import List

@dataclass
class VNFType:
    name: str
    cpu_demand: float
    memory_demand: float
    storage_demand: float

@dataclass
class ServiceChain:
    id: str
    vnfs: List[VNFType]
    traffic_demand_mbps: float

class VNFCatalog:
    def __init__(self, vnf_types: List[VNFType]):
        self.vnf_types = {v.name: v for v in vnf_types}

    def get(self, name: str) -> VNFType:
        return self.vnf_types[name]
