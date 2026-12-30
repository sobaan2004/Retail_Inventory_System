FILE_NAME = "prod_data.txt"

def save_prod(product) :

    with open("prod_data.txt" , "a" ) as file :

        file.write(
            f"{product['product_id']} ,"
            f"{product['product_name']} ,"
            f"{product['product_category']} ,"
            f"{product['product_price']} ,"
            f"{product['product_quantity']} \n"
        )

def load_prod() :

    prod_list = [] 

    with open("prod_data.txt" ,"r" ) as file :

        for i in file :
            data = i.strip().split(",")

            product = {
                "product_id" : data[0] ,
                "product_name" : data[1] ,
                "product_category" : data[2] ,
                "product_price" : float(data[3]) ,
                "product_quantity" : int(data[4])
            }

            prod_list.append(product)

    return prod_list

def update_prod_data(product) :

    with open("prod_data.txt" , "w") as file :

        for i in product :
            file.write(
                f"{i["product_id"]},"
                f"{i["product_name"]},"
                f"{i["product_category"]},"
                f"{i["product_price"]},"
                f"{i["product_quantity"]}\n"
            )
    return product

def save_sales(sales) :

     with open("sales_data.txt" , "a+") as file :

         file.seek(0)

         count = 0

         for i in file :
             if i.strip() :
                 count += 1

         sales_id = f"S{count+1:03d}"
         print("the generated sales id : " , sales_id)
                 

         file.write(
             f"{sales_id},"
             f"{sales["product_id"]},"
             f"{sales["product_name"]},"
             f"{sales["product_category"]},"
             f"{sales["product_price"]},"
             f"{sales["product_quantity"]},"
             f"{sales["total_amount"]}\n"
         )
     return sales

def view_sales() :

    sales_list = [] 

    with open("sales_data.txt" , "r") as file :

        for i in file :
            data = i.strip().split(",") 
            sales = {
                "sales_id" : data[0] ,
                "product_id" : data[1] ,
                "product_name" : data[2] ,
                "product_category" : data[3] ,
                "product_price" : float(data[4]) ,
                "product_quantity" : int(data[5]) ,
                "total_amount" : float(data[6])
            }

            sales_list.append(sales)
    return sales_list


            

         


        



