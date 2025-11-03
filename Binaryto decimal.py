def binTodec(binary_str):
    decimal = 0
    binary = binary_str[::-1]
    for i in range(len(binary)):
        decimal += int(binary[i]) * (2 ** i)
    return decimal


binary = input("Enter binary number: ")
print("Binary to decimal is:", binTodec(binary))