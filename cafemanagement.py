#shop mangement
print("welcome to cafe !😊")
menu={"pasta":20,"gobi rice":60,"chicken manchuria":120,"biriyani":200}
key=menu
user=input("please enter item:")
ordered_item=[]
if user in menu:
    print(f"{user} 👉 {menu[user]} ")
    ordered_item.append(menu[user])
    order=input('do you want to place an other order(yes/no):')
    if order =='yes':
        user1=input("add other item:")
        print(f"{user1} 👉 {menu[(user1)]}")
        ordered_item.append(menu[user1])
    elif order=='no':
        print("see you next time😊")
    else:
        print("sorry 😓 currently the item not avilable")
else:
    print(f"Sorry, we don't have {user}")
print(f'COST:{ordered_item}\nTOTAL COST:{sum(ordered_item)}')


