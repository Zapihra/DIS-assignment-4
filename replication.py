import postgresConnect as postgre

from pymongo import MongoClient

#based on AI suggestion on replication, but not copied as is

def replication():

    uri = "mongodb://localhost:27018/,localhost:27019?replicaSet=rs0"
    mongoConn  = MongoClient(uri)
    db = mongoConn["DIS"]
    col = db["StoreData"]

    postgreConn = postgre.connectionOpen()
    pgCursor = postgreConn.cursor()

    pipeline = [
    {"$match": {"operationType": {"$in": ["insert", "update", "replace", "delete"]}}}]


    with col.watch(pipeline, full_document='updateLookup') as stream:
        for change in stream:

            #print("Change detected in MongoDB:")
            operationType = change["operationType"]
            doc = change.get("fullDocument", {})
            print(doc)

            if operationType == "insert":
                updateCheck = doc.get("Product_ID")
                print(updateCheck)

                if updateCheck is not None:
                    pgCursor.execute("""INSERT INTO "orderInfo" ("Payment_Method", "Order_Status", "Shipping_Method", \
                        "Delivery_Days", "Return_Flag", "Return_Reason", "Sales_Representative", "Promotion_Code", \
                            "Customer_Rating", "Inventory_Level", "Transaction_ID", "Store_ID", "Order_Year", \
                            "Sales_Channel", "Product_ID") VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                    (doc["Payment_Method"], doc["Order_Status"], doc["Shipping_Method"], int(doc["Delivery_Days"]), \
                     doc["Return_Flag"], doc["Return_Reason"], doc["Sales_Representative"], doc["Promotion_Code"], \
                     float(doc["Customer_Rating"]), int(doc["Inventory_Level"]), doc["Transaction_ID"],doc["Store_ID"], \
                     int(doc["Order_Year"]), doc["Sales_Channel"], doc["Product_ID"]))

            elif operationType == "update": 
                pass

            elif operationType == "delete":
                pass

            elif operationType == "replace":
                pass

            postgreConn.commit()

    mongoConn.close()
    postgre.connectionClose(postgreConn)

replication()