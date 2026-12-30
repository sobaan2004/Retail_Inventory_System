from file_handling import load_prod , update_prod_data , save_sales , view_sales

def record_sales() :

    prod = load_prod() 

    sales_id = input("enter the product_id for sales :")

    for i in prod :
        if i["product_id"].strip() == sales_id :
            print("\nproduct found ...")

            print("Product ID :" , i["product_name"])
            print("Product Quantity :" , i["product_quantity"])
            print("Product price :" , i["product_price"])

            quantity = int(input("enter the quantity :"))

            if quantity <= 0 :
                print("invalid quantity..")

            elif quantity > i["product_quantity"] :
                print("Insufficient Stock!..")

            else :
                i["product_quantity"] -= quantity

                total =  quantity * i["product_price"]

                sales = {
                    "product_id" : i["product_id"] ,
                    "product_name" : i["product_name"] ,
                    "product_category" : i["product_category"],
                    "product_price" : i["product_price"],
                    "product_quantity" : quantity ,
                    "total_amount"  : total
                 }

                update_prod_data(prod)
                save_sales(sales)
                
                print("\nsales record added")
                print("Total amount :" , total)
            break
                
    else :
        print("invalid product ID...")     

def generate_bill() :

    search_id = input("enter the sales ID to generate bill :")

    with open("sales_data.txt" , "r") as file :
         for i in file :
             data = i.strip().split(",")

             if data[0] == search_id :
                 print("\n======CUSTOMER BILL=======")
                 print("Sales_ID : " , data[0])
                 print("Product_ID :" , data[1])
                 print("Product_Name :", data[2])  
                 print("Product_Category :" , data[3])
                 print("Product_price :" , data[4])
                 print("Product_quantity :" , data[5])
                 print("Total_Amount :" , data[6])  
                 print("============================")
                 break
         else :
             print("invalid id....")  

def view_sales_report() :

    prod = view_sales() 

    print("======SALES REPORT..======")

    for i in prod :
        print("\nSales ID :" , i["sales_id"])
        print("product_name :" , i["product_name"])
        print("price :", i["product_price"])
        print("Quantity :" , i["product_quantity"])
        print("Total :" , i["total_amount"])


