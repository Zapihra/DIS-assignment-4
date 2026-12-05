import psycopg2
import sys

def connectionOpen():
    conn_string = "host='localhost' dbname='SalesData' user='postgres' password='Admin'"

    try:
        conn = psycopg2.connect(conn_string)

        return conn

    except Exception as e:
        raise Exception(e)    

def connectionClose(conn):
    
    conn.close()
    return

def fetchInfo(conn):
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM public." +  + "s")
    
    records = cursor.fetchall()

    for record in records:
        print(record)
    cursor.close()
    return
        

def postgreRead(productInfo, orderInfo, transactionInfo):

    conn = connectionOpen()
    cursor = conn.cursor()

    #cursor.execute("SELECT * FROM public.product")

    if productInfo != "":
        idCheck = productInfo.split("P")
            
        if idCheck[0] == "" and idCheck[1].isdigit():
            cursor.execute("""SELECT * FROM product WHERE "Product_ID" = (%s)""", (productInfo,))
        else:
            cursor.execute("""SELECT * FROM product WHERE "Product_Name" = (%s)""", (productInfo,))

    elif transactionInfo != "":
        cursor.execute("""SELECT * FROM "trasnactionInfo" WHERE "Transaction_ID" = (%s)""", (transactionInfo,))

    elif orderInfo != "":
        cursor.execute("""SELECT * FROM "orderInfo" WHERE "Order_ID" = (%s)""", (orderInfo,))

    records = cursor.fetchall()
    
    if len(records) == 1:
        print(records)

    elif len(records) > 1:
        for record in records:
            print(record)
    else:
        print("No data")

    connectionClose(conn)
    return

def postgeReadWide(searchInfo, searchValue):

    conn = connectionOpen()
    cursor = conn.cursor()
    listOfHeadersTransactionInfo = [
        "Transaction_ID", "Store_ID", "Payment_Method", 
        "Order_Status", "Shipping_Method", "Delivery_Days",
        "Return_Flag", "Return_Reason", "Sales_Representative", "Promotion_Code",
        "Customer_Rating", "Inventory_Level"]

    listOfHeadersProduct = [
        "Product_ID","Product_Name", "Product_Category", "Product_Subcategory",
        "Quantity"]

    listOfHeadersOrderInfo = [
        "Order_ID", "Unit_Price", "Discount_Percentage", "Sales_Amount", "Cost_Amount",
        "Profit", "Order_Year", "Sales_Channel"]

    listOfIntegerHeaders = ["Quantity", "Delivery_Days","Inventory_Level", "Order_Year"]

    if searchValue.isdigit() and searchInfo in listOfIntegerHeaders:
        searchValue = int(searchValue)
    else:
        searchValue = float(searchValue)

    if searchInfo in listOfHeadersTransactionInfo:
        
        query = """SELECT * FROM "transactionInfo" WHERE "{searchInfo}" = %s""".format(searchInfo=searchInfo)
        cursor.execute(query, (searchValue,))

    elif searchInfo in listOfHeadersProduct:

        query = """SELECT * FROM product WHERE "{searchInfo}" = %s""".format(searchInfo=searchInfo)
        cursor.execute(query, (searchValue,))   

    elif searchInfo in listOfHeadersOrderInfo:

        query = """SELECT * FROM "orderInfo" WHERE "{searchInfo}" = %s""".format(searchInfo=searchInfo)
        cursor.execute(query, (searchValue))

    else:
        print("No data in postgreSQL")
        connectionClose(conn)
        return

    records = cursor.fetchall()
            
    if len(records) == 1:
        print(records)
    elif len(records) > 1:
        for record in records:
            print(record)

    connectionClose(conn)
    return

def postgreWrite(choise, info):
    conn = connectionOpen()
    cursor = conn.cursor()

    if choise == 3:
        query = """SELECT * FROM product WHERE "Product_ID" = %s"""
        cursor.execute(query, (info[0],))
    
        records = cursor.fetchall()
                
        if len(records) > 1:
            print("Product with this ID already exists")
        else:
            cursor.execute("""INSERT INTO product ("Product_ID", "Product_Name", "Product_Category", "Product_Subcategory", "Quantity") VALUES ({}, {}, {}, {}, {})""",
            (info[0], info[1], info[2], info[3], info[4]))

    if choise == 5:
        query = """SELECT * FROM "orderInfo" WHERE "Order_ID" = %s AND "Product_ID = %s"""
        cursor.execute(query, (info[0], info[8]))

        if len(records) > 1:
            print("Order with this ID and product already exists")
        else:
            cursor.execute("""INSERT INTO "orderInfo" ("Order_ID", "Unit_Price", "Discount_Percentage", "Sales_Amount", "Cost_Amount", "Profit", "Order_Year", "Sales_Channel", "Product_ID") \
                VALUES ({}, {}, {}, {}, {}, {}, {}, {}, {})""", (info[0], info[1], info[2], info[3], info[4], info[5], info[6], info[7], info[8]))

    conn.commit()
    cursor.close()
    connectionClose(conn)
    return

def postgreUpdate(database, info):
    conn = connectionOpen(database)
    cur = conn.cursor()

    #if database == "owner":
    #    cur.execute("UPDATE " + database +"s SET name = (%s), email = (%s) WHERE email = (%s)", (info[1], info[2], info[0]))

    #if database == "cat":
    #    cur.execute("UPDATE " + database +"s SET name = (%s), breed = (%s), age = (%s) WHERE name = (%s) AND age = (%s)", (info[2], info[3], info[4], info[0], info[1]))


    conn.commit()
    cur.close()
    connectionClose(conn)
    return

def postgreDelete(choise):

    return