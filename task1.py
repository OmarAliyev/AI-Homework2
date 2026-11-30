import pandas as pd


books = pd.DataFrame({
    "Title": ["Pyhton" , "C#" , "1984", "Java", "Pride and Prejudice", "Crime and Punishment"],
    "Author": ["Omar" , "Farid" , "George Orwell","Alim","Jane Austen","Fyodor Dostoyevsky"],
    "Year Published": [2020,2022,1949,2016,1813,1866],
    "Price": [20,30,25,32,18,40]

})

print("All Books: ")
print(books)


avrg_price = books["Price"].mean()
print("\nAvarage price")
print(avrg_price)

new_books = books[books["Year Published"]>2015]
print("\n After 2015: ")
print(new_books)


sorted_books = books.sort_values(by="Price",ascending=True)
print("\n Sorted books")
print(sorted_books)

