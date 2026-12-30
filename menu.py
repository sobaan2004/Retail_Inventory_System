from operations import add_product , view_all_products , search_products , update_products , delete_products ,available_stocks
from sales import record_sales , generate_bill , view_sales_report

def main_menu():

    while True:

        print("\n===== INTELLIGENT RETAIL SYSTEM =====")
        print("1. Add New Product")
        print("2. View All Products")
        print("3. Search Product")
        print("4. Update Product Details")
        print("5. Delete Product")
        print("6. Record a Sale")
        print("7. Generate Customer Bill")
        print("8. View Available stock")
        print("9. View Sales Report")
        print("10. Exit")

        choice = input("Enter your choice: ")

        if choice == "1" :
            add_product()

        elif choice == "2" :
            view_all_products()

        elif choice == "3" :
            search_products()

        elif choice == "4" :
            update_products()

        elif choice == "5" :
            delete_products()

        elif choice == "6" :
            record_sales()

        elif choice == "7" :
            generate_bill()

        elif choice == "8" :
            available_stocks()

        elif choice == "9" :
            view_sales_report()
        
        elif choice == "10":
            print("exit  Retail System!")
            break

        else :
            print("please enter a valid option..")


main_menu()