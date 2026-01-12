import pandas as pd

df = pd.read_csv("dataset_knapsack_harga.csv")

print("=== DATASET HARGA + NUTRISI ===")
print(df)

print("\n=== JENIS MAKANAN DALAM DATASET ===")
for i, row in df.iterrows():
    print(f"{i+1}. {row['name']}")

print("\n=== HARGA PER MAKANAN ===")
for i, row in df.iterrows():
    print(f"{row['name']}: Rp {row['harga_per_kg']} per kg | Rp {row['harga_per_100g']} per 100g")

print("\n=== NUTRISI PROTEIN PER 100g ===")
for i, row in df.iterrows():
    print(f"{row['name']}: {row['protein_per_100g']} g protein per 100g")


print("\n=== CEK SELESAI ===")
