#Inventory
veg=['brinjal','tomato','onion','carrot','potato','cucumber','green chilli']
quantity=[20,15,7,8,10,15,12]
price=[65,25,20,10,25,30,15]
actual_price=[30,15,10,5,20,25,12]
sold=[0,0,0,0,0,0,0]
total_revenue=0
total_profit=0
user_name=[]
user_mobile=[]
user_bills=[]
#---------------Main Function---------------
while True:
    print("\n---Welcome To BG Market-------")
    print("1.Owner")
    print("2.User")
    print("3.Exit")
    role=int(input("select role:"))
    #---------------Owner section-------------------
    if role ==1:
        while True:
            user_name=input("enter username:")
            if user_name=='geethika':
                break
            else:
                print("enter correct username:")
        while True:
            password=int(input("enter password:"))
            if password==1898:
                 break
            else:
                print("enter correct password:")
                         
                
        while True:
            print("\n---Owner Menu---")
            print("1.View Inventory")
            print("2.Add Item")
            print("3.Update Item")
            print("4.Remove Item")
            print("5.view User Details") 
            print("6.View Total Revenue")
            print("7.View Report")
            print("8.Sales Report")
            print("9.Exit")
            ch=int(input("Enter your choice:"))
            #View Inventory
            if ch==1:
                print("\n---Inventory---")
                for v,q,p in zip(veg,quantity,price):
                    print("{veg:<15} {quantity:<10} {price:<10}".format(veg=v, quantity=q, price=p))
 

            #Add Item        
            elif ch==2:
                v=input("Enter vegetable name:")
                q=float(input("Enter quantity (kgs):"))
                p=float(input("Enter price per kg:"))
                actual_p=float(input("enter cost price:"))
                veg.append(v)
                quantity.append(q)
                price.append(p)
                sold.append(0)
                actual_price.append(actual_p)
                print("Item added successfully")

            #Update Item    
            elif ch==3:
                v=input("Enter vegetable name to update:")
                if v in veg:
                    idx=veg.index(v)
                    new_qnty=float(input("enter new qnty"))
                    new_price=float(input("enter new price"))
                    quantity[idx]=new_qnty
                    price[idx]= new_price
                    print(" item updated successfully")
                else:
                    print("Item not found")

            #Remove Item        
            elif ch==4:
                v=input("Enter vegetable name to remove:")
                if v in veg:
                    idx=veg.index(v)
                    veg.pop(idx)
                    quantity.pop(idx)
                    price.pop(idx)
                    sold.pop(idx)
                    actual_price.pop(idx)
                    print("Item removed successfully")
                else:
                    print("Item not found")

            #View users Details
            elif ch==5:
                print("\nUsers Details")
                for name,mobile,bills in zip(user_name,user_mobile,user_bills):
                    print("user_name:",name,"user_mobile:",mobile,"user_bills:",bills)

            #View Total Revenue        
            elif ch==6:
                for p,s in zip(price,sold):
                    revenue=p*s
                    total_revenue+=revenue
                    print("Total Revenue: Rs", total_revenue)
               
               
            #View Report       
            elif ch==7:
                print("\nREPORT")
                for v,p,actual_p,s in zip(veg,price,actual_price,sold):
                    revenue=p*s
                    profit=s*(p-actual_p)
                    total_revenue+=revenue
                    total_profit+=profit
                    print("veg:",v,"revenue:",revenue,"profit:",profit)
                print("total revenue:",total_revenue)
                print("total profit:",total_profit)

            #Sales Report
            elif ch==8:
                print("\nSales Report")
                total_sales=0
                for v,s,p in zip(veg,sold,price):
                    sales_amt=s*p
                    total_sales+=sales_amt
                    print("veg:",v,"sold:",s,"sales_amt:",sales_amt)
                print("Total sales:",total_sales)    
                    
            #Exit Owner
            elif ch==9:
                break
            else:
                print("Invalid choice")
      #----------------USER SECTION-------------------
    elif role==2:
        while True:
            print("\n----Welcome To BG Vegetable Market----")
            name=input("Enter Your name:")
            while True:
                mobile=input("Enter Your Mobile Number:")
                if len(mobile)==10:
                    break
                else:
                    print("enter correct mobile number:")
            cart_items=[]
            cart_q=[]
            cart_p=[]
            cart_amt=[]
            while True:
                print("\n---USER MENU----")
                print("1.View Inventory")
                print("2.add to cart")
                print("3.View Cart")
                print("4.Remove Cart")
                print("5.Modify Cart")
                print("6.Billing")
                ch=int(input("Enter your chioce:"))
                # View Inventory
                
                if ch==1:
                    print("\n---Inventory---")
                    for v,p in zip(veg,price):
                        print("veg:",v,"price:",p)
                        
                #Add to cart
                elif ch==2:
                    item=input("what do you want:")
                    if item in veg:
                        q=int(input("how many kgs you want:"))
                        idx=veg.index(item)
                        if q<=quantity[idx]:
                            amount=q*price[idx]
                            quantity[idx]-=q
                            cart_items.append(item)
                            cart_q.append(q)
                            cart_p.append(price[idx])
                            cart_amt.append(amt)
                            
                            print("Item added to cart successfully!")
                            
                        else:
                            print("out of stock")
                        
                    else:
                        print("Item is not available")
                        
                #View cart
                elif ch==3:
                    if not cart_items:
                        print("cart is empty!")
            
                    print("\n----View Cart----")
                    for item,q,p,amt in zip(cart_items,cart_q,cart_p,cart_amt):
                        print("cart_items:",item,"cart_q:",q,"cart_p:",p,"cart_amt:",amt)
                                            
                                            
                #Remove cart
                elif ch==4:
                    item=input("enter item to remove:")
                    if item in cart_items:
                        idx=cart_items.index(item)
                        veg_idx=veg.index(item)
                        quantity[veg_idx]+=cart_q[idx]
                        sold[veg_index]-=cart_q[idx]
                        cart_items.pop(idx)
                        cart_q.pop(idx)
                        cart_p.pop(idx)
                        cart_amt.pop(idx)
                        print("Items removed successfully!")
                        
                    else:
                        print("items not found in cart!")
                                            
                #Modify cart
                elif ch==5:
                    item=input("enter item name to modify:")
                    if item in cart_items:
                        idx=cart_items.index(item)
                        veg_idx=veg.index(item)
                        new_q=int(input("enter new quantity:"))
                        if new_q<=quantity[veg_idx]:
                            cart_q[idx]=new_q
                            cart_amt[idx]=new_q*cart_p[idx]
                            print("cart updated!")
                        else:
                            print("Not enough stock")
                    else:
                        print("item not found in cart!")
                        
                            
                #Billing
                elif ch==6:
                    total_bill=0
                    for item ,q in zip(cart_items,cart_q):
                        idx=veg.index(item)
                        cart_p.append(price[idx])
                        amt=q*price[idx]
                        cart_amt.append(amt)
                        total_bill+=amt
                        for item,q,p,amt in zip(cart_items,cart_q,cart_p,cart_amt):
                            print("cart_items:",item,"cart_q:",q,"cart_p:",p,"cart_amt:",amt)
                            print("---------------------")
                            print("Total bill:",total_bill)
                            #to clear all the items in cart
                            cart_items.clear()
                            cart_q.clear()
                            cart_p.clear()
                            cart_amt.clear()
                                  
            new_user==input("\nNew user?(yes/no):")
            if next_user=='no':
                break
            elif next_user=='yes':
                continue
            else:
                print("invalid choice")
    elif role==3:
        break
    else:
        print("invalid role")
