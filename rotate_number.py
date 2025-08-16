def rotate_number(number):
    
    n = len(str(number))
    list1 = []
    rotate_number=number
    
    while True:
        last_part = rotate_number % 10
        first_part = rotate_number // 10

        rotate_number = last_part * (10 ** (n-1)) + first_part
        list1.append(rotate_number)

        if rotate_number == number:
            break

    return list1
    
print(rotate_number(197))   