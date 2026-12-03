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
        

def postgreRead(productInfo, transactionInfo):

    conn = connectionOpen()
    cursor = conn.cursor()

    #cursor.execute("SELECT * FROM public.product")

    if productInfo != "":
        idCheck = productInfo.split("P")
            
        if idCheck[0] == "" and idCheck[1].isdigit():
            cursor.execute("""SELECT * FROM product WHERE "Product_ID" = (%s)""", (productInfo,))
        else:
            cursor.execute("""SELECT * FROM product WHERE "Product_Name" = (%s)""", (productInfo,))

    if transactionInfo != "":
        cursor.execute("""SELECT * FROM "orderInfo" WHERE "Transaction_ID" = (%s)""", (transactionInfo,))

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
    listOfHeadersOrderInfo = [
        "Transaction_ID", "Store_ID", "Payment_Method", 
        "Order_Status", "Shipping_Method", "Delivery_Days",
        "Return_Flag", "Return_Reason", "Sales_Representative", "Promotion_Code",
        "Customer_Rating", "Inventory_Level", "Order_Year", "Sales_Channel"]

    listOfHeadersProduct = [
        "Product_ID","Product_Name", "Product_Category", "Product_Subcategory",
        "Quantity", "Unit_Price", "Discount_Percentage", "Sales_Amount", "Cost_Amount",
        "Profit"]

    listOfIntegerHeaders = ["Quantity", "Delivery_Days","Inventory_Level", "Order_Year"]

    if searchValue.isdigit() and searchInfo in listOfIntegerHeaders:
        searchValue = int(searchValue)
    else:
        searchValue = float(searchValue)

    if searchInfo in listOfHeadersOrderInfo:
        
        query = """SELECT * FROM "orderInfo" WHERE "{searchInfo}" = %s""".format(searchInfo=searchInfo)
        cursor.execute(query, (searchValue,))

        records = cursor.fetchall()
        
        if len(records) == 1:
            print(records)
        elif len(records) > 1:
            for record in records:
                print(record)

    elif searchInfo in listOfHeadersProduct:

        query = """SELECT * FROM product WHERE "{searchInfo}" = %s""".format(searchInfo=searchInfo)
        cursor.execute(query, (searchValue,))

        records = cursor.fetchall()
        
        if len(records) == 1:
            print(records)
        elif len(records) > 1:
            for record in records:
                print(record)
    
    else:
        print("No data in postgreSQL")

    connectionClose(conn)
    return

def postgreWrite(database, info):
    conn = connectionOpen(database)
    cur = conn.cursor()
    
    if database == "owner":
        cur.execute("INSERT INTO " + database + "s VALUES (%s, %s)", (info[0],info[1]))

    elif database == "cat":
        cur.execute("INSERT INTO " + database + "s VALUES (%s, %s, %s)", (info[0],info[1], info[2]))

    conn.commit()
    cur.close()
    connectionClose(conn)
    return

def postgreUpdate(database, info):
    conn = connectionOpen(database)
    cur = conn.cursor()

    if database == "owner":
        cur.execute("UPDATE " + database +"s SET name = (%s), email = (%s) WHERE email = (%s)", (info[1], info[2], info[0]))

    if database == "cat":
        cur.execute("UPDATE " + database +"s SET name = (%s), breed = (%s), age = (%s) WHERE name = (%s) AND age = (%s)", (info[2], info[3], info[4], info[0], info[1]))

    conn.commit()
    cur.close()
    connectionClose(conn)
    return