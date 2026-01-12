import pandas as pd

food_df = pd.read_csv("food.csv")
nutrient_df = pd.read_csv("nutrient.csv")
food_nutrient_df = pd.read_csv("food_nutrient.csv")

print("=== Dataset Loaded ===")
print(f"Food rows: {len(food_df)}")
print(f"Nutrient rows: {len(nutrient_df)}")
print(f"Food Nutrient rows: {len(food_nutrient_df)}\n")

protein_info = nutrient_df[nutrient_df["name"].str.contains("Protein", case=False)]
print("=== Protein Nutrient Info ===")
print(protein_info)

protein_id = int(protein_info.iloc[0]["id"])
print(f"\nProtein nutrient_id = {protein_id}\n")

protein_values = food_nutrient_df[food_nutrient_df["nutrient_id"] == protein_id]

print("=== 10 Baris Protein Pertama ===")
print(protein_values.head(10))

protein_merged = protein_values.merge(food_df, left_on="fdc_id", right_on="fdc_id")

protein_merged = protein_merged[["fdc_id", "description", "amount"]]
protein_merged.rename(columns={"amount": "protein_per_100g"}, inplace=True)

print("\n=== 10 Data Protein + Nama Makanan ===")
print(protein_merged.head(10))

keywords = {
    "egg": "Telur",
    "tempeh": "Tempe",
    "tofu": "Tahu",
    "chicken": "Ayam",
    "mackerel": "Ikan Kembung",
    "spinach": "Bayam",
    "rice": "Beras",
    "milk": "Susu",
    "bean": "Kacang Hijau"
}

filtered_rows = []

print("\n=== FILTERED TARGET FOODS ===")
for key, label in keywords.items():
    result = protein_merged[protein_merged["description"].str.contains(key, case=False, na=False)]
    
    if not result.empty:
        print(f"\n--- {label} ({key}) ---")
        print(result.head(5))
        filtered_rows.append(result)

final_foods = pd.concat(filtered_rows).drop_duplicates("fdc_id")

print("\n===============================")
print("=== FINAL DATASET (NUTRISI) ===")
print("===============================")
print(final_foods)

final_foods.to_csv("dataset_nutrisi_usda.csv", index=False)
print("\nFile 'dataset_nutrisi_usda.csv' berhasil dibuat!")