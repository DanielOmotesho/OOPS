#Bubble Sort is a simple sorting algorithm that repeatedly compares two adjacent elements and swaps them if they are in the wrong order.
#sorting
my_list = [6,3,9,3,8,7]
my_list.sort(reverse = False)
print(my_list)
my_list.sort(reverse = True)
print(my_list)
#true means descending order
#false means ascending

#bubble sorting
my_list2 = [6,3,9,3,8,7]

for i in range(0,len(my_list2)):
    for j in range(i,len(my_list2)):
        if my_list2[i]< my_list2[j]:
            my_list2[i],my_list2[j] = my_list2[j],my_list2[i]

print(my_list)



