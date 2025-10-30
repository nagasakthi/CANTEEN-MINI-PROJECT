# menu={
#     1:{'name':'Curd Rice','price':50},
#     2:{'name':'Sambar Rice','price':60},
#     3:{'name':'Variety Rice','price':60},
#     4:{'name':'Mini Lunch','price':100},
#     5:{'name':'Indian Meals','price':120}
# }

# def show_menu():
#    print('\n ----- CANTEEN MENU -----')
#    for key in menu:
#     item = menu[key]
#     print(f'{key}.{item['name']} - {item['price']}')
#    print("-------------------")

# def take_order():
#     order={}
#     while True:
#         try:
#             choice=int(input("Enter item number to order (0 to finish):"))
#             if choice == 0:
#                 break
#             if choice not in menu:
#                 print("Invalid choice,try again")
#                 continue
#             qty = int(input("Enter quantity of {menu[choice]['name']}:  "))
#             if qty <= 0:
#                 print('quantity must be positive')
#                 continue
#             if choice in order:
#                 order[choice] += qty
#             else:
#                 order[choice] = qty
#         except ValueError:
#             print("please enter valid number")
#     return order

# def bill(order):
#     print('\n---------BILL---------')
#     total = 0
#     for item_no, qty in order.items():
#         item = menu[item_no]
#         cost = item['price'] * qty
#         total += cost
#         print(f'{item['name']} x {qty} = {cost}')
#     print(f"Total Amount: {total}")
#     print("-----------------------")

# def main():
#     print("Welcome ot the Canteen")
#     while True:
#         print("\n 1. Show Menu\n2. Take Order\n3. Exit")
#         choice = input("Enter your choice:")
#         if choice == '1':
#             show_menu()
#         elif choice == '2':
#             show_menu()
#             order = take_order()
#             if order:
#                 bill(order)
#             else:
#                 print("NO items ordered")
#         elif choice == '3':
#             print("Thank you for visiting. Goodbye!")
#             break
#         else:
#             print("Invalid option, please try again.")
# main()