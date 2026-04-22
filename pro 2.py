import pandas as pd
class Ingredient:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity
    def use_item(self, amount):
        self.quantity = self.quantity - amount
df = pd.read_csv("morning_stock.csv")
df = df.rename(columns={"Qty_kg": "Current_Quantity"})
row = df[df["Ingredient"] == "Coffee Beans"]
name = row.iloc[0]["Ingredient"]
qty = row.iloc[0]["Current_Quantity"]
item = Ingredient(name, qty)
item.use_item(2.5)
df.loc[df["Ingredient"] == "Coffee Beans", "Current_Quantity"] = item.quantity
df.to_csv("evening_stock.csv", index=False)
print(df)