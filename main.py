# 1) Ask the user to enter marks for 4 subjects: math, english, science, and hindi.
math=int(input("enter math score:"))
english=int(input("enter english score:"))
science=int(input("enter science score:"))
hindi=int(input("enter hindi score:"))
# Store each mark in its own variable.

# 2) Add all 4 subject marks and store the total in `sum`.
sum=math+english+hindi+science
# 3) Print the total marks stored in `sum`.
print("total marks for all subjects is",sum)
# 4) Calculate the percentage:

# - Divide `sum` by 400 (total maximum marks for 4 subjects, assuming each is out of 100)

# - Multiply the result by 100

# Store the final value in `perc`.
perc=sum/4
# 5) Print the percentage stored in `perc`.
print("total percentage for all marks is ",perc)