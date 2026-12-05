from pymongo import MongoClient

def openConnection():

    try: 
        uri = "mongodb://localhost:27018/,localhost:27019?replicaSet=rs0"
        client  = MongoClient(uri)
        
        return client

    except Exception as e:
        raise Exception(e)

def closeConnection(conn):

    conn.close()

def mongodbRead(customerInfo, storeInfo, transactionInfo):
    conn = openConnection()
    db = conn["DIS"]
    col = db["StoreData"]

    if customerInfo != "":
        idCheck = customerInfo.split("C")
        if idCheck[1].isdigit():
            res = list(col.find({"Customer_ID": customerInfo}))
        else:
            res = list(col.find({"Customer_Name": customerInfo}))

    elif storeInfo != "":
        idCheck = storeInfo.split("-")
        if idCheck[0].isupper() and idCheck[1].isdigit():
            res = list(col.find({"Store_ID": storeInfo, "Store_Name": { "$regex": ".*" }}))

        else:
            res = list(col.find({"Store_Name": storeInfo}))
    else:
        res = list(col.find({"Transaction_ID": transactionInfo}))

    numCheck = len(res)
    if  numCheck > 0:
        for blob in res:
            print(blob)
    else:
        print("No data")
    
    closeConnection(conn)

def mongodbReadWide(searchInfo, searchValue):
    conn = openConnection()
    db = conn["DIS"]
    col = db["StoreData"]

    listOfHeaders = [
    "Transaction_ID", "Order_ID", "Customer_ID", "Customer_Name",
    "Customer_Age", "Customer_Gender", "Customer_Segment", "Order_Date",
    "Order_Time", "Store_ID", "Store_Name", "Country", "Region",
    "City", "Product_ID", "Payment_Method", "Order_Status", "Shipping_Method", "Delivery_Days",
    "Return_Flag", "Return_Reason", "Sales_Representative", "Promotion_Code",
    "Customer_Rating", "Inventory_Level"]

    listOfIntegerHeaders = ["Customer_Age", "Delivery_Days", "Inventory_Level"]

    if searchInfo in listOfHeaders:
        if searchValue.isdigit() and searchInfo in listOfIntegerHeaders:
            searchValue = int(searchValue)
        else:
            searchValue = float(searchValue)

        res = list(col.find({searchInfo: searchValue}))

        numCheck = len(res)
        if  numCheck > 0:
            for blob in res:
                print(blob)
    else:
        print("No data in MongoDB")
    
    closeConnection(conn)

def mongodbWrite(choise, info):
    conn = openConnection()
    db = conn["DIS"]
    col = db["StoreData"]

    if choise == 1:

        res = list(col.find({"Customer_ID": info[1]}))

        if len(res) > 0:
            print("Customer already exists in database")
            print("Modify customer by using modify data")
            
        else:
            col.insert_one({"Transaction_ID": [info[8]],"Order_ID": [info[0]], "Customer_ID": info[1], "Customer_Name": info[2], "Customer_Age": info[3], "Customer_Gender": info[4], "Customer_Segment": info[5], "Order_Date": info[6], "Order_Time": info[7]})

    elif choise == 2:

        res = list(col.find({"Store_ID": info[0]}))
        if len(res) > 0:
            print("Store already exists in database")
            print("Modify store by using modify data")
        else:
            col.insert_one({"Store_ID": info[0], "Store_Name": info[1], "Country": info[2], "Region": info[3], "City": info[4]})

    elif choise == 4:
        res = list(col.find({"Transaction_ID": info[0], "Payment_Method": { "$regex": ".*" }}))

        if len(res) > 0:
            print("Transaction already exists in database")
            print("Modify transaction by using modify data")
        else:
            col.insert_one({"Transaction_ID": info[0], "Store_ID": info[1], "Product_ID": info[2], "Payment_Method": info[3], "Order_Status": info[4], "Shipping_Method": info[5], "Delivery_Days": info[6], "Return_Flag": info[7], "Return_Reason": info[8], "Sales_Representative": info[9], "Promotion_Code": info[10], "Customer_Rating": info[11], "Inventory_Level": info[12]})
    
    closeConnection(conn)
    return

def mongodbUpdate(table, choise, info):
    conn = openConnection()
    db = conn["DIS"]
    col = db["StoreData"]

    if table == 1:
        if choise == 1:
            col.update_one({"Customer_ID": info[0]}, {"$push": {"Transaction_ID": info[1], "Order_ID": info[2], "Order_Date": info[3], "Order_Time": info[4]}})

        elif choise == 2 :    
            col.update_one({"Customer_ID": info[0]}, {"$set": {}})
    #col.update_one({"Customer_ID": info[1]}, {"$push": {"Transaction_ID": info[8], "Order_ID": info[0]}})



    #col.update_one({"name": info[0], "age": info[1]}, {"$set": {"name": info[2], "breed": info[3], "age": info[4]}})

    closeConnection(conn)
    return

def mongodbDelete():

    return