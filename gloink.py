print("Welcome to the shoddy list add-inator 9000. I will run you through a series of questions to get us started.")
numbers1 = int(input(f"How many numbers should be in the first list?\n"))
numbers2 = int(input(f"How many numbers should be in the second list?\n"))
list1 = []
list2 = []
list3 = []
for i in range(numbers1):
    number = int(input(f"What number do you wanna add? ({i+1}/{numbers1})"))
    list1.append(number)
for i in range(numbers2):
    number = int(input(f"Now, what number do you wanna add for the second list? ({i+1}/{numbers2})"))
    list2.append(number)
def addthelists(l1, l2, l3):
    for i in range(len(l1)):
        product = l1[i]+l2[i]
        if product >= 10:
            product = product-10
        l3.append(product)
    print(l3)
    return l3  
addthelists(list1, list2, list3)
#i'm close to at least producing the output of the first example, but i dont know how to do the carryover yet.