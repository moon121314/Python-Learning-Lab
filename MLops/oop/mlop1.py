from dataclasses import dataclass


@dataclass
class TrainingConfig:

    model_name: str
    epochs: int = 10
    learning_rate: float = 0.001
    batch_size: int = 32

    def __post_init__(self):

        if not self.model_name.strip():
            raise ValueError(
                "Model name is required"
            )

        if self.epochs <= 0:
            raise ValueError(
                "Epochs must be positive"
            )

        if not 0 < self.learning_rate <= 1:
            raise ValueError(
                "Invalid learning rate"
            )

        if self.batch_size <= 0:
            raise ValueError(
                "Invalid batch size"
            )

config = TrainingConfig(
    model_name="Fraud Detection",
    epochs=20
)

print(config)