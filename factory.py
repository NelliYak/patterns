class Dog:
    def speak(self):
        return "Гав!"

class Cat:
    def speak(self):
        return "Мяу!"

def create_animal(animal_type):
    if animal_type == "dog":
        return Dog()
    elif animal_type == "cat":
        return Cat()
    return None

# Пример использования
if __name__ == "__main__":
    dog = create_animal("dog")
    cat = create_animal("cat")
    print(f"Собака: {dog.speak()}")
    print(f"Кошка: {cat.speak()}")
