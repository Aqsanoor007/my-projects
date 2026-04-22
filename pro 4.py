import pandas as pd
class Product:
    def __init__(self, prod_id, price):
        self.prod_id = prod_id
        self.price = price
    def apply_discount(self, percent_off):
        self.price = self.price - (self.price * percent_off / 100)
df = pd.read_csv("products.csv")
electronics = df[df["Category"] == "Electronics"].copy()
new_prices = []
for index, row in electronics.iterrows():
    item = Product(row["Product_ID"], row["Price"])
    item.apply_discount(20)
    new_prices.append(item.price)
electronics["Price"] = new_prices
electronics["Promo_Active"] = "Yes"
electronics.to_excel("holiday_promos.xlsx", index=False)
print(electronics)