#in linear search we check each element one by one ntil we find the required element or reach the end of the list.
# an array can hold multiple elements

arr = list (map (int , input ("enter the numbers-").split()))
print (arr)
key = int(input("which number wuld you like to locate?"))

for i in range(0,len(arr)):
    if arr[i] == key:
        print ("key exists")

    else:
        print ("key does not exist")
