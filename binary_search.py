#cuts the data in half by finding the midpoint and identifying if the number/data is bigger or smaller

def binary_search(arr,low,high,key):
    if low <= high:
        
        mid = (low+high) //2

        if arr[mid]==key:
            return mid

        elif arr[mid]<key:
            return binary_search(arr,mid+1,high,key)

        else: 
            return binary_search(arr,low,mid-1,key)

        return -1

print (binary_search([1,2,3,4,5,6,7],0,6,6))
        
        
    