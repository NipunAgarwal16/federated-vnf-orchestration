import tensorflow as tf

def build_resource_prediction_model(input_dim: int, hidden_units=64) -> tf.keras.Model:
    """
    Simple MLP for predicting resource usage / placement scores
    based on local traffic/VNF stats.
    """
    inputs = tf.keras.Input(shape=(input_dim,))
    x = tf.keras.layers.Dense(hidden_units, activation="relu")(inputs)
    x = tf.keras.layers.Dense(hidden_units, activation="relu")(x)
    outputs = tf.keras.layers.Dense(1, activation="linear")(x)
    model = tf.keras.Model(inputs=inputs, outputs=outputs)
    model.compile(
        optimizer=tf.keras.optimizers.Adam(1e-3),
        loss="mse",
        metrics=["mae"],
    )
    return model
