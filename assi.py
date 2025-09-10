 # ASSIGNMENT 1 
 # TASK 1 and task 2
list1 = list(map(int, input("Enter first list values: ").split()))
list2 = list(map(int, input("Enter second list values: ").split()))
mergelist = list1 +list2
mergelist.sort()
print (mergelist)
print ( max(mergelist))
print ( min(mergelist))


#task 3 dictionary

#  Dictionary of birthdays
birthdays = {
    "Anam": "03/14/2003",
    "Faiqa": "01/17/2005",
    "AAA": "12/10/1095"
}


print("Welcome to the birthday dictionary. We know the birthdays of:")
print("Anam")
print("Faiqa")
print("AAA")

#  Ask user
name = input("Who's birthday do you want to look up? ")

#  Show result
print(name + "'s birthday is " + birthdays[name] + ".")


#task 4
sample_dict={
    "name":"Anam",
    "age":25,
    "salary":8000,
    "city":"ATK"
}
keys=["name", "city"]
new_dict = {k: sample_dict[k] for k in keys}

print(new_dict)