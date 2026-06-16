a = [1 ,2 , 3, 4, 5 , 0 ,0 ,0]
b = [4 , 5 , 7]

result = []


stack = []

i = j = 0
while i < len(a):
    
    if a[i] >= b[j]:
        stack.append((i-1 , b[j]))
        i+=1
        j+=1
    else:
        i+=1

for index , element in stack:
    a.pop()
    a.insert(index , element)
    
while j < len(b):
    a.append(b[j])
        
