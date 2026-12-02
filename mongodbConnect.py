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

openConnection()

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