# import asyncio
# from asyncio import create_task
#
#
#
# async def calculate_squares(n):
#     print("starting of function")
#     await asyncio.sleep(2)
#     print("ending of function")
#     return  f"hello{n}"
#
# async def main():
#     lst = [ 12 , 3, 4, 5]
#     tasks = [create_task(calculate_squares(l)) for l in lst]
#     # result = await asyncio.gather(*tasks)
#     # print(result)
#     for task in tasks:
#         result = await task
#         print(result)
# asyncio.run(main())


# n = 1986
#
# odd_sum  , even_sum = 0 , 0
#

def calculate_sum(number ,even_sum ,odd_sum):

    curr_number , remaining = (number%10, number//10)
    if curr_number%2==0:
        even_sum+=curr_number
    else:
        odd_sum+=curr_number
    if remaining == 0:
        return even_sum , odd_sum
    return calculate_sum(remaining , even_sum , odd_sum)


even_sum , odd_sum = calculate_sum(1986 , 0 , 0)
# print(even_sum , odd_sum)


arr = [4 , 4, 5,2,1]


def findMajority(arr, n):
    candidate = -1
    votes = 0

    # Finding majority candidate
    for i in range(n):
        if (votes == 0):
            candidate = arr[i]
            votes = 1
        else:
            if (arr[i] == candidate):
                votes += 1
            else:
                votes -= 1
    count = 0

    # Checking if majority candidate occurs more than n/2
    # times
    for i in range(n):
        if (arr[i] == candidate):
            count += 1

    if (count > n // 2):
        return candidate
    else:
        return -1


# arr = [ 1 ,2 , 3, 4, 5, 5 ]
# n = len(arr)
# majority = findMajority(arr, n)
# print(" The majority element is :" ,majority)



x = {'a':1 , "b":1 , "c":1}
y = {'a':1 , "b":1 , "c":1}

print(x==y)


def calculate_difference(x ,y):
    size = len(x)
    match_count = 0
    for i , j in zip(x.keys() , y.keys()):
        if i==j:
            match_count+=1
    return size - match_count

ans=calculate_difference(x , y)
print(ans)