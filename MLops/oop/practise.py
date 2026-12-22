from dataclasses import dataclass

@dataclass
class PredictionResult:
    model_name: str
    prediction: str
    confidence: float
    
    
result = PredictionResult(
    model_name="Fraud Detection",
    prediction="Fraud",
    confidence=0.97
)


print(result.prediction)
print(result.confidence)