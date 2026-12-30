from file_handling import save_prod , load_prod , update_prod_data

def add_product() :

    prod_id = input("enter the product id :")
    prod_name = input("enter the product name : ")
    prod_category = input("enter the product category : ")
    price = float(input("enter the price of the product :"))
    quantity = int(input("enter the quatity : "))

    product = {
        "product_id" : prod_id ,
        "product_name" : prod_name ,
        "product_category" : prod_category ,
        "product_price" : price ,
        "product_quantity" : quantity
    }

    save_prod(product)

    print("\nthe product record is added..")

def view_all_products() :

    prod = load_prod() 

    if len(prod) == 0 :
        print("their are  no products in the inventory")

    else :
        print("ALL PRODUCTS IN THE INVENTORY ")
        for i in prod :
            for key , value in i.items() :
                print(key , ":" , value)
            print("----------------------")

def search_products() :

    prod_1 = load_prod() 

    search_id = input("enter the product ID to search :")

    for i in prod_1 :
        data = i["product_id"].strip()
        if data == search_id :
            print("\nproduct found...")
            for key , value in i.items() :
                print(key , ":" , value)
            break
    else :
         print("product not found...")

def update_products() :

    prod_2 = load_prod()

    search_id = input("enter the product ID to update :")

    for i in prod_2 :
        data = i["product_id"].strip()
        if data == search_id :
            print("\nproduct found...")
            for key , value in i.items() :
                print(key , ":" , value)
        print("\n")
        print("1.update price")
        print("2.update quantity")

        while True :
            
             choice_1 = input("select the option :")
                 
             if choice_1 == "1" :
                   i["product_price"] = float(input("enter the price to update :"))
                   break
                   

             elif choice_1 == "2" :
                    i["product_quantity"] = int(input("enter the quantity to update :"))
                    break
                
             else :
                    print("invalid option try again..")

        update_prod_data(prod_2)
        print("product deatails updated  successfully...")
        break   
                
    else :
         print("invalid id...")

def delete_products() :

     prod_3 = load_prod()

     delete_id = input("enter the product ID to delete :")

     for i in prod_3 :
             data = i["product_id"].strip()
             if data == delete_id :
                 print("\nproduct found...")
                 for key , value in i.items() :
                     print(key , ":" , value)

                 print("\n")
                 choice = input("CONFIRM DELETE PRODUCT DEATAILS(yes , no) :")
                 if choice == "yes" :
                     prod_3.remove(i)
                     update_prod_data(prod_3)
                     print("product deleted..")
                 else : 
                     print("deletion cancelled...")

def available_stocks() :

     prod_4 = load_prod() 

     print("available stocks..")

     for i in prod_4 :
          print("\nproduct_id :" ,i["product_id"])
          print("product_name :" , i["product_name"])
          print("Availale stock :" , i["product_quantity"])

    
          

          

                    



            