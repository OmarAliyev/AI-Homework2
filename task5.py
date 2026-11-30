
import pandas as pd

df = pd.DataFrame({
    "Movie": ["Avatar", "Titanic", "Inception","Avatar", "Joker", "Titanic","Inception", "Avatar", "Joker","Titanic", "Inception", "Avatar"],
    "City": ["Baku", "Ganja", "Sumgayit","Baku", "Ganja", "Sumgayit","Baku", "Ganja", "Sumgayit","Baku", "Ganja", "Sumgayit"],
    "Tickets Sold": [120, 90, 75, 150, 80, 110,95, 130, 100, 85, 105, 140]
})


print("DataFrame: ")
print(df)

print("\nTickets sold for each movie: ")
movie_sales = df.groupby("Movie")["Tickets Sold"].sum()
print(movie_sales)

print("\nTickets sold for each city: ")
city_sales = df.groupby("City")["Tickets Sold"].sum()
print(city_sales)

print("\nMovie with the highest sales: ")
top_movie = movie_sales.idxmax()
top_sales = movie_sales.max()

print(f"{top_movie}: {top_sales} tickets")
