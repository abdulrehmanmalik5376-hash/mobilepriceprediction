import pandas as pd
import random

brands = {
    "Apple": [
        ("iPhone 13", 120000),
        ("iPhone 14", 165000),
        ("iPhone 15", 220000),
        ("iPhone 16", 270000),
        ("iPhone 17 Pro", 340000)
    ],
    "Samsung": [
        ("S23", 150000),
        ("S24", 200000),
        ("S24 Ultra", 280000)
    ],
    "Google": [
        ("Pixel 8", 170000),
        ("Pixel 9", 220000)
    ]
}

conditions = {
    "Excellent": 1.00,
    "Good": 0.90,
    "Average": 0.80,
    "Poor": 0.65
}

storage_options = [64, 128, 256, 512]
ram_options = [4, 6, 8, 12]

rows = []

for _ in range(5000):

    brand = random.choice(list(brands.keys()))

    model, base_price = random.choice(brands[brand])

    storage = random.choice(storage_options)

    ram = random.choice(ram_options)

    battery = random.randint(70, 100)

    condition = random.choice(list(conditions.keys()))

    pta = random.choice(["PTA", "Non-PTA"])

    jailbreak = random.choice(["Yes", "No"])

    price = base_price

    if storage == 128:
        price += 10000
    elif storage == 256:
        price += 25000
    elif storage == 512:
        price += 50000

    if ram == 8:
        price += 7000
    elif ram == 12:
        price += 15000

    price += (battery - 80) * 1200

    price *= conditions[condition]

    if pta == "Non-PTA":
        price -= 40000

    if jailbreak == "Yes":
        price -= 15000

    price += random.randint(-5000, 5000)

    rows.append([
        brand,
        model,
        storage,
        ram,
        battery,
        condition,
        pta,
        jailbreak,
        int(price)
    ])

df = pd.DataFrame(rows, columns=[
    "brand",
    "model",
    "storage",
    "ram",
    "battery_health",
    "condition",
    "pta_status",
    "jailbreak",
    "price"
])

df.to_csv("dataset/mobile_prices.csv", index=False)

print("Dataset Created Successfully!")
print(df.head())