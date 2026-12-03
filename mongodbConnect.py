from pymongo import MongoClient

def openConnection():

    try: 
        uri = "mongodb://localhost:27017/"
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
    "Order_Time", "Sales_Channel", "Store_ID", "Store_Name", "Country", "Region",
    "City", "Product_ID", "Payment_Method", "Order_Status", "Shipping_Method", "Delivery_Days",
    "Return_Flag", "Return_Reason", "Sales_Representative", "Promotion_Code",
    "Customer_Rating", "Inventory_Level", "Order_Year"]

    listOfIntegerHeaders = ["Customer_Age", "Delivery_Days", "Inventory_Level", "Order_Year"]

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

def mongodbWrite(info):
    conn = openConnection()
    db = conn["DIS"]
    col = db["StoreData"]

    col.insert_one({"name": info[0], "breed": info[1], "age": info[2]})
    closeConnection(conn)
    return

def mongodbUpdate(info):
    conn = openConnection()
    db = conn["DIS"]
    col = db["StoreData"]

    col.update_one({"name": info[0], "age": info[1]}, {"$set": {"name": info[2], "breed": info[3], "age": info[4]}})

    closeConnection(conn)
    return