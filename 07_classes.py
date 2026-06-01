# /// script
# requires-python = ">=3.11"
# ///
# 07_classes.py - クラスとオブジェクト指向

class Animal:
    # クラス変数
    count = 0

    def __init__(self, name, sound):
        self.name = name      # インスタンス変数
        self.sound = sound
        Animal.count += 1

    def speak(self):
        return f"{self.name} says {self.sound}!"

    def __repr__(self):
        return f"Animal({self.name!r})"


# 継承
class Dog(Animal):
    def __init__(self, name):
        super().__init__(name, "Woof")

    def fetch(self, item):
        return f"{self.name} fetches the {item}!"


# 使用例
cat = Animal("Cat", "Meow")
dog = Dog("Rex")

print(cat.speak())
print(dog.speak())
print(dog.fetch("ball"))
print(repr(dog))
print(f"動物の数: {Animal.count}")

# isinstance / issubclass
print(isinstance(dog, Dog))     # True
print(isinstance(dog, Animal))  # True（継承関係）
print(issubclass(Dog, Animal))  # True
