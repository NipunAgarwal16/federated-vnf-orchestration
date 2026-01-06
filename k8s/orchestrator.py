from typing import Dict
from .k8s_client import K8sClient

class K8sOrchestrator:
    """
    Orchestrates VNF lifecycle on Kubernetes based on placement decisions.
    """

    def __init__(self, k8s_client: K8sClient, namespace: str, manifest_template: str):
        self.k8s_client = k8s_client
        self.namespace = namespace
        self.manifest_template = manifest_template

    def deploy_service_chain(self, vnf_to_server: Dict[str, str]):
        """
        For each VNF, deploy a Kubernetes deployment with node affinity
        matching the selected server node.
        """
        for vnf_name, node_name in vnf_to_server.items():
            overrides = {
                "image": f"registry.local/{vnf_name}:latest",
                "resources": {
                    "requests": {"cpu": "500m", "memory": "512Mi"},
                    "limits": {"cpu": "1", "memory": "1Gi"},
                },
            }
            # TODO: add nodeAffinity for node_name in template before create
            self.k8s_client.deploy_vnf_from_template(self.namespace, self.manifest_template, overrides)
