#menu
menu={
    'pizza':190,
    'salad':50,
    'coffe':30,
    'french fries':70,
    'choco lava':80
}

#Greet
print("WELCOME TO OUR CAFE")
print("--MENU--")
print("1.Pizza:rs.190\n2.Salad:rs.50\n3.Coffe:rs.30\n4.French Fries:rs.70\n5.Choco Lava:rs.80\n")
#To get food order
item1=input("Enter your food order : ").lower()
#cost
cost=0
if item1 in menu:
    print(f'Your order {item1} has been placed')
    cost+=menu[item1]
else:
    print(f'The order {item1} is not available')
#for second order
order2=input("Do you want to order another food? (Yes/No) : ").lower()
if order2=='yes':
    item2=input("Enter your food order : ").lower()
    if item2 in menu:
        print(f'Your order {item2} has been placed')
        cost += menu[item2]
    else:
        print(f'The order {item2} is not available')
#Entering the overall cost
print()
print(f'The cost of your order is {cost}')
print()
print('THANK YOU VISIT AGAIN')