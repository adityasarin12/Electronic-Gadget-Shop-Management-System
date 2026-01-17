import random
import datetime
import mysql.connector as stor
db=stor.connect(host="localhost",user="root",password="Your Password",database="database name")
if db.is_connected():
    print(" --------------------------------- ")
    print("        Connected To SERVER        ")     # Establishing Connection To MY-SQL.
    print(" --------------------------------- ")

def new_sell():
    bno=random.randint(0,999999)     # Generating Random Bill No.
    cid=int(input("Enter Customer ID:"))
    cna=input("Enter Customer Name:")
    cur=db.cursor()
    cur.execute('select * from cust_details ')
    data=cur.fetchall() 
    for i in data :
        if i[0] == cid:
            break
    else:
        print("********New Customer********")
        cid1=cid
        con=input("Enter 10 digit Phone Number:")
        while len(con)<10 or len(con)>10:        # Checking for Valid Phone Number.
            print("Invalid Phone Number!!!")
            con=input("Enter 10 digit Phone Number:")
        ad=input("Enter Customer's Address:")
        idp=input("Enter Valid Id Proof:")
        em=input("Enter Customer's Email:")
        query='insert into cust_details values({},"{}","{}","{}","{}","{}")'.format(cid1,cna,con,ad,idp,em)
        cur.execute(query)
        db.commit()
    
    pr=input("Enter Product Bought:")
    cr=input("Enter Company:")
    mo=input("Enter Model:")
    dp=input("Enter Date of Purchasing(yyyy-mm-dd):")
    ta=int(input("Enter Amount (in rupees):"))
    ds=int(input("Enter Discount(in %):"))
    apy=ta-((ta/100)*ds)                     # Calculating Discount.
    exw=int(input("Enter Extended Warranty:"))
    ey=int(input("Enter EMI Years:"))
    for i in range(1):
        if ey ==0:
            intr=0
            emi=0
            break
        else:
            intr=int(input("Enter rate of interest(in %):"))
            ir=intr/100
            tm=ey*12
            emi=ta*ir*ey+(ta/tm)                 # Calculating Monthly EMI.
    x=input("Payment by Cash/Card/Cheque/UPI:-")
    qu='insert into monthlysales values({},{},"{}","{}","{}","{}","{}",{},{},{},{},{},{})'.format(bno,cid,cna,pr,cr,mo,dp,ta,ds,apy,exw,ey,emi)
    cur.execute(qu)
    db.commit()
    print("---Thank You for Purchasing :) ---")


    def bill():
            d=datetime.datetime.now()
            print(" --------------------------------- ")
            print("           Craze Gadgets           ")   # Printing Bill.
            print(" --------------------------------- ")
            print('      ',d)
            print("Bill No.:-","              ",bno)
            print("Customer ID :-","          ",cid)
            print("Customer Name:-","    ",cna)
            print("Product Bought:-","   ",pr)
            print("About:-","   ",cr,mo)
            print("Date Purchased:-","    ",dp)
            print(" --------------------------------- ")
            print("Total Amount:-","       ","₹",ta)
            print("Monthly EMI:-","          ",emi)
            print("Paid By :-","             ",x)
            print(" --------------------------------- ")
    print(" --------------------------------- ")
    ca=input('''Save Trees Save Paper
Want to Generate Bill(Y/N):-''')
    if ca in'Nn':
        print("---You are a True Environmentalist :) --- ")
        print(" --------------------------------- ")
    elif ca in 'Yy':
        bill()
    else:
        print("Try Again!")
    

def cust():
    cid=int(input("Enter Customer ID:"))
    cna=input("Enter Customer Name:")
    con=input("Enter 10 digit Phone Number:")
    while len(con)<10 or len(con)>10:     # Checking for Valid Phone Number.
            print("Invalid Phone Number!!!")
            con=input("Enter 10 digit Phone Number:")
    ad=input("Enter Customer's Address:")
    idp=input("Enter Valid Id Proof:")
    em=input("Enter Customer's Email:")
    que='insert into cust_details values({},"{}","{}","{}","{}","{}")'.format(cid,cna,con,ad,idp,em)
    cur.execute(que)
    db.commit()
    print(" --------------------------------- ")
    print("    Hurray New Customer Added :)   ")
    print(" --------------------------------- ")


def ssearch ():
    bno=int(input("Enter Bill No. to Continue Search:-"))
    cur=db.cursor()
    cur.execute('select * from monthlysales order by date_of_purchasing')
    data=cur.fetchall()
    f=0
    for i in data :
        if i[0] == bno:
            f=1
            print('Bill No.','Customer ID','Customer Name','Product Bought','Company','Model','Date of Purchasing','Amount','Discount','Amount payable','Extended Warranty','EMI Years','Monthy EMI',sep=',')
            print(i[0:12])
            print(" --------------------------------- ")
            f=2
    else:
        if f==1:
            pass
        elif f==2:
            pass
        else:
            print("---Enter a Valid Bill No.---")


def stock():
    sid=int(input("Enter Stock ID:"))
    pna=input("Enter Product Name:")
    comp=input("Enter Company:")
    model=input("Enter Model:")
    qty=int(input("Enter Quantity:"))
    prc=int(input("Enter Price (in rupees):"))
    quer='insert into stock values({},"{}","{}","{}",{},{})'.format(sid,pna,comp,model,qty,prc)
    cur=db.cursor()
    cur.execute(quer)
    db.commit()
    print(" --------------------------------- ")
    print("            Stock Added!!!         ")
    print(" --------------------------------- ")
    

def update():
    print("a.Update Quantity")
    print("b.Update Price")
    c=input("Enter your Choice(a or b):")
    if c=='a':
        sid=int(input("Enter Stock ID:"))
        qty=int(input("Enter New Quantity:"))
        cur=db.cursor()
        query='update stock set quantity={} where stock_id={}'.format(qty,sid)
        cur.execute(query)
        db.commit()
        print(" --------------------------------- ")
        print("         Quantity Updated!!!       ")
        print(" --------------------------------- ")
    elif c=='b':
        sid=int(input("Enter Stock ID:"))
        prc=int(input("Enter New Price (in rupees):"))
        cur=db.cursor()
        query='update stock set price={} where stock_id={}'.format(prc,sid)
        cur.execute(query)
        db.commit()
        print(" --------------------------------- ")
        print("          Price Updated!!!!        ")
        print(" --------------------------------- ")
    else:
        print(" --------------------------------- ")
        print("     Wrong Choice Try AGAIN!!!     ")
        print(" --------------------------------- ")

        
def disp():
    print("a.Display Customer's details")
    print("b.Display Monthly Sales Record")
    print("c.Display Stocks Record")
    c=input("Enter your Choice(a-c):")
    cur=db.cursor()
    if c=='a':
        print('cust_id','\t','customer_name','\t','contact_no','\t','Address','\t','id_proof','\t','Email')
        cur.execute('select * from cust_details')
        data=cur.fetchall()
        for i in data :
            print(i)
    elif c =='b':
        print('Bill No.','\t','Customer ID','\t','Customer Name','\t','Product Bought','\t','Company','\t','Model','\t','Date of Purchasing','\t','Amount','\t','Discount','\t','Amount payable','\t','Extended Warranty','\t','EMI Years','\t','Monthy EMI')
        cur.execute('select * from monthlysales order by date_of_purchasing')
        data=cur.fetchall()
        for i in data :
            print(i)
    elif c=='c':
        print('stock_id','\t','Product_Name','\t','Company','\t','Model','\t','Quantity','\t','Price')
        cur.execute('select * from stock')
        data=cur.fetchall()
        for i in data :
            print(i)
    else:
        print("---Wrong Choice---")


while True:
    print("=========Main Menu=========")     # Main Function
    print("1.Enter New Purchase")
    print("2.Enter New Customer detail")
    print("3.Search a Purchase")
    print("4.Manage Stock")
    print("5.Update Stock")
    print("6.Display Record")
    print("7.Exit")
    ch=int(input("Enter Your Choice(1-7):"))
    cur=db.cursor()
    if ch ==1:
        new_sell()
    elif ch ==2:
        cust()
    elif ch==3:
        ssearch()
    elif ch==4:
        stock()
    elif ch==5:
        update()
    elif ch==6:
        disp()
    elif ch==7:
        print("-----Powering Off-----")
        break
    else:
        print("----Wrong Choice Try Again----")
