try:
    x = int(input("Enter the value of a :"))
    ans = 10 / x

except ZeroDivisionError:
    print("divide zero not allowed")

except ValueError:
    print("Invalid input")

else:
    print(f"ans = {ans}")

finally:
    print("End of the program...")