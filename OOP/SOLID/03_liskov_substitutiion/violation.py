class Report:
    def generate(self):
        return "General report"
    
class ModelReport(Report):
    def generate(self):
        return 100

def display(report):
    print(report.generate().upper())
    
display(Report())
display(ModelReport())