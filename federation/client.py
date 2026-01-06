from typing import Callable, Dict, Any
import numpy as np
import tensorflow as tf

class FLClient:
    """
    Local client in a decentralized / cross-silo FL setting.
    Each client represents an NFV site (edge or central DC) with local traces.
    """

    def __init__(
        self,
        client_id: str,
        data_loader_fn: Callable[[], tuple],
        model_fn: Callable[[], tf.keras.Model],
    ):
        self.client_id = client_id
        self.data_loader_fn = data_loader_fn
        self.model_fn = model_fn
        self.model = model_fn()

    def local_train(self, global_weights: Dict[str, np.ndarray], epochs: int = 1, batch_size: int = 32):
        x_train, y_train = self.data_loader_fn()
        self.model.set_weights(global_weights)
        history = self.model.fit(
            x_train,
            y_train,
            epochs=epochs,
            batch_size=batch_size,
            verbose=0,
        )
        updated_weights = self.model.get_weights()
        num_samples = x_train.shape[0]
        return updated_weights, num_samples, history.history

    def evaluate(self, weights: Dict[str, np.ndarray]):
        x_test, y_test = self.data_loader_fn()
        self.model.set_weights(weights)
        loss, mae = self.model.evaluate(x_test, y_test, verbose=0)
        return {"loss": loss, "mae": mae}
