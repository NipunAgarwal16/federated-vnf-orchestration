from typing import List, Dict, Any
import numpy as np

from .client import FLClient
from .aggregation import fed_avg

class FLCoordinator:
    """
    Orchestrates decentralized FL rounds over NFV sites.
    """

    def __init__(self, clients: List[FLClient], rounds: int = 20):
        self.clients = clients
        self.rounds = rounds
        self.global_weights = None

    def initialize(self):
        # Use model from first client as reference
        self.global_weights = self.clients[0].model.get_weights()

    def train(self, local_epochs: int = 1, batch_size: int = 32):
        if self.global_weights is None:
            self.initialize()

        for r in range(self.rounds):
            updates = []
            for client in self.clients:
                updated_weights, num_samples, _ = client.local_train(
                    self.global_weights,
                    epochs=local_epochs,
                    batch_size=batch_size,
                )
                updates.append((updated_weights, num_samples))

            self.global_weights = fed_avg(updates)

    def get_global_model_weights(self) -> list:
        return self.global_weights
