list = []
counter = 0

string = input("Enter string: ")

for i in range(len(string) - 1):
        if string[i+1] == string[i]:
            counter = counter + 1

list.append(string[i] + ":" + str(counter + 1))
    
print(list)