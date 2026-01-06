from kubernetes import client, config
from pathlib import Path
from typing import Dict, Any
import yaml

class K8sClient:
    """
    Thin wrapper around Kubernetes Python client for deploying VNFs as pods.
    """

    def __init__(self, in_cluster: bool = False):
        if in_cluster:
            config.load_incluster_config()
        else:
            config.load_kube_config()
        self.apps_v1 = client.AppsV1Api()
        self.core_v1 = client.CoreV1Api()

    def deploy_vnf_from_template(self, namespace: str, template_path: str, overrides: Dict[str, Any]):
        with open(Path(template_path), "r") as f:
            manifest = yaml.safe_load(f)

        # Apply overrides (e.g., image, resources, labels)
        spec = manifest["spec"]["template"]["spec"]["containers"][0]
        if "image" in overrides:
            spec["image"] = overrides["image"]
        if "resources" in overrides:
            spec["resources"] = overrides["resources"]

        return self.apps_v1.create_namespaced_deployment(namespace=namespace, body=manifest)

    def delete_deployment(self, namespace: str, name: str):
        self.apps_v1.delete_namespaced_deployment(
            name=name,
            namespace=namespace,
            body=client.V1DeleteOptions(propagation_policy="Foreground"),
        )
