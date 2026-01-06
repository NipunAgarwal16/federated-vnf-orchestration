import requests
from typing import List

class SDNControllerClient:
    """
    Minimal REST client to an SDN controller (e.g., ONOS or OpenDaylight)
    to install flow rules for VNF chains.
    """

    def __init__(self, base_url: str, auth: tuple | None = None):
        self.base_url = base_url.rstrip("/")
        self.auth = auth

    def install_path_flow(self, path: List[str], traffic_selector: dict, traffic_treatment: dict):
        """
        Install flow rules along given path.
        The actual payload depends on the controller API.
        """
        # TODO: Convert path + selector/treatment to controller-specific JSON
        payload = {
            "path": path,
            "selector": traffic_selector,
            "treatment": traffic_treatment,
        }
        r = requests.post(f"{self.base_url}/flows", json=payload, auth=self.auth, timeout=5)
        r.raise_for_status()

    def clear_flows(self):
        r = requests.delete(f"{self.base_url}/flows", auth=self.auth, timeout=5)
        r.raise_for_status()
