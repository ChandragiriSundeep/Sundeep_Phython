class Car:
    wheels=4

    def __init__(self,name,model,color):
        self.name=name
        self.model=model
        self.color=color
    def display(self):
        print(self.wheels)
        print(self.name)
        print(self.model)
        print(self.color)

    
c= Car("BMW","2024","black")
c.display()

print("\n")

c1= Car("Benz","2026","white")
c1.display()


