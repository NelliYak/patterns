class Pizza:
    def __init__(self):
        self.toppings = []
    
    def add_topping(self, topping):
        self.toppings.append(topping)
        return self
    
    def __str__(self):
        return f"Пицца с: {', '.join(self.toppings)}"

# Пример использования
if __name__ == "__main__":
    pizza = (Pizza()
             .add_topping("сыр")
             .add_topping("колбаса")
             .add_topping("грибы"))
    print(pizza)
