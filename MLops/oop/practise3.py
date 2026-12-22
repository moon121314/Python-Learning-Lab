from dataclasses import dataclass


@dataclass
class TrainingConfig:
    model_name : str
    epochs : int
    learning_rate : float
    batch_size: int
    
    
training = TrainingConfig(
    model_name="demo",
    epochs=10,
    learning_rate=5.06,
    batch_size=2
)


print(training.epochs)