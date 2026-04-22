import pandas as pd
class RescuePet:
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age
        self.is_adopted = False
    def process_adoption(self):
        self.is_adopted = True
df1 = pd.read_csv("shelter_A.csv")
df2 = pd.read_csv("shelter_B.csv")
all_data = pd.concat([df1, df2], ignore_index=True)
all_data = all_data.dropna()
dogs = all_data[all_data["Animal_Type"] == "Dog"]
row = dogs.iloc[0]
pet1 = RescuePet(
    row["Pet_Name"],
    row["Animal_Type"],
    row["Age_Years"]
)
pet1.process_adoption()
new_data = pd.DataFrame({
    "Pet_Name": [pet1.name],
    "Animal_Type": [pet1.species],
    "Age_Years": [pet1.age],
    "Adopted": [pet1.is_adopted]
})
new_data.to_csv("successful_adoptions.csv", mode="a", index=False, header=False)
print(new_data)