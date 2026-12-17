contacts = ["Alice","Bob","Charlie","David","Eve"]

user_input =  input ("enter the contact you are looking for-")
print (user_input)


for i in range(0,len(contacts)):
    if  contacts[i] == user_input:
        print (user_input+ " found at index "+ str( i))

        break

    else:
        print ("contact does not exist")

    
