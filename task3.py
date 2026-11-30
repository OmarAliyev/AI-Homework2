import pandas as pd
# 1. DataFrame yaratmaq
foods = pd.DataFrame({
   "Product": ["Rice","Chicken","Salmon","Banana","Almonds","Eggs","Oats","Cheese","Apple","Lentils"],
   "Category": ["Grains","Meat","Fish","Fruit","Nuts","Dairy","Grains","Dairy","Fruit","Legumes"],
   "Calories": [365, 165, 208, 89, 579, 155, 389, 402, 52, 116],
   "Protein": [7.1, 31.0, 20.4, 1.1, 21.2, 13.0, 16.9, 25.0, 0.3, 9.0]
})

print("All foods: ")
print(foods)

high_calories = foods[foods["Calories"]>300]
print("\nHigh calorie: ")
print(high_calories)

avrg_protein = foods.groupby("Category")["Protein"].mean()
print("\nAvarage protein")
print(avrg_protein)


sorted_foods = foods.sort_values(by="Calories",ascending=False)
print("\nSorted Foods by Calories: ")
print(sorted_foods)