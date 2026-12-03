import postgresConnect as postgre
import mongodbConnect as mongo

def main():
    loop = True
    print("Welcome to the assignment 2 code")
    

    while(loop == True):
        print("What do you want to do?")
        print("1) Search databases")
        print("2) Write to database")
        print("3) Modify data in database")
        print("4) Delete data in database")
        print("0) exit")
        print("please give the number: ")

        choise = int(input())

        if (choise == 0):
           print("Thanks for using")
           loop = False 

        elif (choise == 1):
            print("1) Both")
            print("2) MongoDB (Customer data, Store data and Transaction data)")
            print("3) PostgreSQL (Product data and Transaction data)")

            print("Which database do you want to read from? ")

            choise2 = int(input())
                       

            if (choise2 == 1):

                print("What do you want to search for? ")
                print("Transaction_ID, Order_ID, Customer_ID, Customer_Name	\n \
Customer_Age, Customer_Gender, Customer_Segment, Order_Date \n \
Order_Time, Sales_Channel, Store_ID, Store_Name, Country, Region \n \
City, Product_ID, Product_Name, Product_Category, Product_Subcategory \n \
Quantity, Unit_Price, Discount_Percentage, Sales_Amount, Cost_Amount, \n \
Profit, Payment_Method, Order_Status, Shipping_Method, Delivery_Days \n \
Return_Flag, Return_Reason, Sales_Representative, Promotion_Code, \n \
Customer_Rating, Inventory_Level, Order_Year")
                
                searchInfo = input("Give header name: ")
                searchValue = input("Give search value: ")

                print("Searching and printing in both databases for " + searchInfo + " with value " + searchValue)
                postgre.postgeReadWide(searchInfo, searchValue)
                mongo.mongodbReadWide(searchInfo, searchValue)

            elif (choise2 == 2):  
                print("If you do not want to search, just press enter") 
                customerInfo = input("Give customer name or customer id: ")
                storeInfo = input("Give store name or store id: ")
                transactionInfo = input("Give transaction id: ")   

                mongo.mongodbRead(customerInfo, storeInfo, transactionInfo)

            elif (choise2 == 3):

                print("If you do not want to search, just press enter")
                productInfo = input("Give product name or product id: ")
                storeInfo = input("Give store name or store id: ")
                transactionInfo = input("Give transaction id: ")

                postgre.postgreRead(productInfo, transactionInfo)


        elif(choise == 2):
            print("1) Owners")
            print("2) Dogs")
            print("3) Cats")

            print("Which database do you want to write to? ")
            choise2 = int(input())

            if (choise2 == 1):
                name = input("Owner name: ")
                email = input("Email: ")

                postgre.postgreWrite("owner", [name, email])

            elif (choise2 == 2):
                name = input("Dog's name: ")
                breed = input("Dog's breed: ")
                age = int(input("Dog's age: "))

                mongo.mongodbWrite([name, breed, age])

            elif (choise2 == 3):
                name = input("Cat's name: ")
                breed = input("Cat's breed: ")
                age = int(input("Cat's age: "))

                postgre.postgreWrite("cat", [name, breed, age])
            

        elif(choise == 3):
            print("1) Owners")
            print("2) Dogs")
            print("3) Cats")

            print("Which database do you want to modify? ")
            choise2 = int(input())

            if (choise2 == 1):
                postgre.postgreRead("owner")

                email = input("What is the email? ")
                
                newName = input("New name: ")
                newEmail = input("New email: ")

                postgre.postgreUpdate("owner", [email, newName, newEmail])

            elif (choise2 == 2):
                mongo.mongodbRead()
                name = input("What is the dogs name? ")
                age = int(input("What is the dogs age? "))

                newName = input("New name: ")
                newBreed = input("New breed: ")
                newAge = int(input("New age: "))

                mongo.mongodbUpdate([name, age, newName, newBreed, newAge])


            elif (choise2 == 3):
                postgre.postgreRead("cat")

                name = input("What is the cats name? ")
                age = input("What is the cats age? ")

                newName = input("New name: ")
                newBreed = input("New breed: ")
                newAge = int(input("New age: "))

                postgre.postgreUpdate("cat", [name, age, newName, newBreed, newAge])
main()