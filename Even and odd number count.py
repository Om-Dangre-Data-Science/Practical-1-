count=1
even_num_count=0
odd_num_count=0
while count<=10:
    a=int(input("enter a number:"))
    if a%2==0:
            print("it is a even number")
            even_num_count+=1
    else:
            print("it is odd number")
            odd_num_count+=1
            count+=1
            print("total count of even numbers are:",even_num_count)
            print("total count of even numbers are:",odd_num_count)

