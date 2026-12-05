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
    {"$match": {"operationType": {"$in": ["insert", "update", "delete"]}}}]

    with col.watch(pipeline, full_document='updateLookup', full_document_before_change= 'required') as stream:
        for change in stream:

            #print("Change detected in MongoDB:")
            operationType = change.get("operationType")
            doc = change.get("fullDocument", {})
            
            if operationType == "insert":
                updateCheck = doc.get("Product_ID")
                print("insert " + updateCheck)

                if updateCheck is not None:
                    pgCursor.execute("""INSERT INTO "transactionInfo" ("Payment_Method", "Order_Status", "Shipping_Method", \
                        "Delivery_Days", "Return_Flag", "Return_Reason", "Sales_Representative", "Promotion_Code", \
                            "Customer_Rating", "Inventory_Level", "Transaction_ID", "Store_ID", "Product_ID") \
                                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                    (doc["Payment_Method"], doc["Order_Status"], doc["Shipping_Method"], int(doc["Delivery_Days"]), \
                     doc["Return_Flag"], doc["Return_Reason"], doc["Sales_Representative"], doc["Promotion_Code"], \
                     float(doc["Customer_Rating"]), int(doc["Inventory_Level"]), doc["Transaction_ID"],doc["Store_ID"], \
                     doc["Product_ID"]))

            elif operationType == "update": 

                updateCheck = doc.get("Product_ID")
                print(doc)
                print("update " + updateCheck)

                if updateCheck is not None:
                    query =  """UPDATE "transactionInfo" SET "Payment_Method"= (%s), "Order_Status"= (%s), "Shipping_Method"= (%s), \
                        "Delivery_Days"= (%s), "Return_Flag"= (%s), "Return_Reason"= (%s), "Sales_Representative"= (%s), "Promotion_Code"= (%s), \
                            "Customer_Rating"= (%s), "Inventory_Level"= (%s) WHERE "Transaction_ID"= (%s) AND "Product_ID"= (%s) """

                    pgCursor.execute(query,((doc["Payment_Method"], doc["Order_Status"], doc["Shipping_Method"], int(doc["Delivery_Days"]), \
                                         doc["Return_Flag"], doc["Return_Reason"], doc["Sales_Representative"], doc["Promotion_Code"], \
                                         float(doc["Customer_Rating"]), int(doc["Inventory_Level"]), doc["Transaction_ID"], \
                                         doc["Product_ID"])))
                    
            elif operationType == "delete":
                preImage = change.get("fullDocumentBeforeChange", {})
                
                productId = preImage.get("Product_ID")
                print("delete " + productId)
                if preImage and productId:
                    query = """DELETE FROM "transactionInfo" WHERE "Product_ID" = (%s) AND "Transaction_ID" = (%s)"""
                    pgCursor.execute(query, (productId, preImage.get("Transaction_ID")))
                
            postgreConn.commit()

    mongoConn.close()
    postgre.connectionClose(postgreConn)

replication()