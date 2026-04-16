from data_package import cleaner
from data_package import analyzer

i = input("Enter a comma-separated list of numbers (e.g., 12, 5, 12, 8 , 21): ")
myList = i.split(",")
n = [int(x.strip()) for x in myList]
newList = cleaner.remove_duplicates(n)

print("Cleaned and unique data:", newList)
print("--------------------")
print("Mean:", analyzer.calculate_mean(newList))
print("Maximum: ", analyzer.find_maximum(newList))
print("Minimum: ", analyzer.find_minimum(newList))
