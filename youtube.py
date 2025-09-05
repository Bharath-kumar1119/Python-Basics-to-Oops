num = int(input("Give the number to check whether it is odd or even"))
def even_or_odd(num):
    '''this function finds whether the number is even or odd'''

    if num%2 == 0:
      print(f"The Number is {num} Even")
    else:
        print(f"The Number is {num } Odd")
    # return even_or_odd


'''Call the Function'''
even_or_odd(num)
