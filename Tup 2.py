my_set = {1,2,2,2,3,4,4,4}
print("Set :", my_set)

my_set.add(5)
print("Update Set:", my_set)

set1 = my_set
set2 = {2,4,4,6}

print("\nset 1", set1)
print("Set 2", set2)
print("Fifference")
print(set1.difference(set2))
print("Symmetric Difference")
print(set1.symmetric_difference(set2))

setc1 = {"green", "blue"}
setc2 = {"blue", "yellow"}
print("Original sets:")
print(setc1)
print(setc2)
setc = setc1.union(setc2)
print("\nUnion of above sets:")
print(setc)
setd = setc1.intersection(setc2)
print("\nintersection of above sets")
