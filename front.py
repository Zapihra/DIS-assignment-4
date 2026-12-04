import postgresConnect as postgre
import mongodbConnect as mongo

def main():
    loop = True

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
            print("1) Add Customer")
            print("2) Add Store")
            print("3) Add Product")
            print("4) Add Transaction")
            print("5) Read from file and add to database")

            choise2 = int(input("What do you want to add? "))

            if (choise2 == 1):
                order_id = input("Order_ID:")
                customer_id = input("Customer_ID: ")
                customer_name = input("Customer_Name: ")
                customer_age = int(input("Customer_Age: "))
                customer_gender = input("Customer_Gender: ")
                customer_segment = input("Customer_Segment: ")
                order_date = input("Order_Date: ")
                order_time = input("Order_Time: ")
                transaction_id = input("Transaction_ID: ")

                mongo.mongodbWrite(choise2,[order_id, customer_id, customer_name, customer_age, customer_gender, customer_segment, order_date, order_time, transaction_id])

            elif (choise2 == 2):
                store_ID = input("Store_ID: ")
                store_Name = input("Store_Name: ")
                country = input("Country: ")
                region = input("Region: ")
                city = input("City: ")

                mongo.mongodbWrite(choise2, [store_ID, store_Name, country, region, city])

            elif (choise2 == 3):
                product_ID = input("Product_ID: ")
                product_Name = input("Product_Name: ")
                product_Category = input("Product_Category: ")
                product_Subcategory = input("Product_Subcategory: ")
                quantity = int(input("Quantity: "))
                unit_Price = float(input("Unit_Price: "))
                discount_Percentage = float(input("Discount_Percentage: "))
                sales_Amount = float(input("Sales_Amount: "))
                cost_Amount = float(input("Cost_Amount: "))
                profit = float(input("Profit: "))

                postgre.postgreWrite(choise2, [product_ID, product_Name, product_Category, product_Subcategory, quantity, unit_Price, discount_Percentage, sales_Amount, cost_Amount, profit])

            elif (choise2 == 4):
                transaction_ID = input("Transaction_ID: ")
                store_ID = input("Store_ID: ")
                product_ID = input("Product_ID: ")
                payment_Method = input("Payment_Method: ")
                order_Status = input("Order_Status: ")
                shipping_Method = input("Shipping_Method: ")
                delivery_Days = int(input("Delivery_Days: "))
                return_Flag = input("Return_Flag: ")
                return_Reason = input("Return_Reason: ")
                sales_Representative = input("Sales_Representative: ")
                promotion_Code = input("Promotion_Code: ")
                customer_Rating = int(input("Customer_Rating: "))
                inventory_Level = int(input("Inventory_Level: "))
                order_Year = int(input("Order_Year: "))
                sales_Channel = input("Sales_Channel: ")
                
                mongo.mongodbWrite(choise2, [transaction_ID, store_ID, product_ID, payment_Method, order_Status, \
                                             shipping_Method, delivery_Days, return_Flag, return_Reason, sales_Representative, promotion_Code, customer_Rating, inventory_Level, order_Year, sales_Channel])
            
            elif (choise2 == 5):
                print("Reading from file and adding to database is not implemented yet")
                # Implement file reading and database insertion logic here
            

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