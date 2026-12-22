class Report:
    def generate(self) -> str:
        return "general report"
    
class ModelReport(Report):
    def generate(self) -> str:
        return "Model accuracy 95%"
    
def display(report:Report):
    print(report.generate().upper())
    
    
display(Report())
display(ModelReport())