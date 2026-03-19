Temperature = int(input("Enter the Temperature :"))
Humidity = int(input("Enter the Humidity :"))
if Temperature>=30 and Humidity>=90:
    print("The Whether is Hot and Humid")
elif Temperature>=30 and Humidity<90:
    print("The Whether is Hot")
elif Temperature<30 and Humidity>=90:
    print("The Whether is Cool and Humid")
elif Temperature<30 and Humidity<90:
    print("The Whether is Cool")
