class Dog:
    # Class variable
    species = "Labrador"

    def __init__(self, name, breed):
        # Instance variables
        self.name = name
        self.breed = breed

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Breed: {self.breed}")
        print(f"Species: {Dog.species}")
        print("-" * 30)

# Create two dog objects of different breeds
dog1 = Dog("Buddy", "Golden Retriever")
dog2 = Dog("Luna", "German Shepherd")

# Display the details of each dog
print("Dog 1 Details:")
dog1.display_details()

print("Dog 2 Details:")
dog2.display_details()




