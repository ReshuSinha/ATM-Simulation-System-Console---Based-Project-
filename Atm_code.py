def pin(p):
 i=0
 global pinc
 while True:
  if p<1000 or p>9999:
    p=int(input(" \nINVALID PIN!!, Re-enter :\n"))
    pinc=p
    i+=1
    if i==4:
     print("\nNO MORE TRIES\n")
     sys.exit()
  else:
   print(" \nCORRECT PIN\n")
   break

def select(s):
 global pinc,c,x,f
 while True:
  if (s==1):
    print(" \n PLEASE ENTER UR OLD PIN\n  ")
    t=int(input())
    if t==pinc:
     print("\n PLEASE ENTER UR NEW PIN\n  ")
     pinc=int(input())
     break
    elif x==4:
     print("\n NO MORE TRIES\n")
     sys.exit()
    else:
     print(" \nWRONG PIN, PLEASE TRY AGAIN \n")
     x+=1
     continue
  elif (s==2):
   pin_check()
   print(f'''\nDATE-30/7/2020   TIME-10:00AM
ACCT NO.: ********      CURRENCY:Rs
CARD NUM: *************
     BALANCE: {f}
          THANK YOU\n ''')
   break
  elif (s==3):
   pin_check()
   m=float(input("ENTER THE AMOUNT \n"))
   while True:
    if f<m:
     print("\n   SORRY! THERE IS NOT ENOUGH BALANCE\n")
     m=float(input("\n  PLEASE ENTER THE AMOUNT AGAIN\n"))
     continue
    else:
     break
   f=f-m
   print(" \nCURRENT STATUS OF YOUR ACCOUNT:" ,f)
   break
  else:
    print("\nTHERE IS NO SUCH CHOICE , PLEASE CHOOSE AGAIN\n")
    c=0
    break


def pin_check():
  global pinc
  l=1
  while True:
   print(" \nPLEASE ENTER UR PIN \n")
   q=int(input())
   if q==pinc:
    input("  \nPRESS ENTER TO PROCEED\n")
    break
   elif l==4:
    print("\n NO MORE TRIES\n")
    sys.exit()
   else:
    print(" \nWRONG PIN , PLEASE TRY AGAIN\n")
    l+=1
    continue
    

def account():
 print('''\n  PLEASE SELECT THE ACCOUNT TYPE \n''')
 print('''          1-CREDIT--->
              2-CURRENT-->
              3-SAVINGS-->\n   ''')
 input()
 

import sys
f=25000.00
x=1
c=1
print('''          WELCOME TO ABC BANK ATM SERVICE\n    ''')
print("PLEASE ENTER UR PIN\n")
pinc=int(input())
pin(pinc)
while True:
  print('''      PLEASE WAIT FOR SEC   \n''')
  print('''      PLEASE SELECT UR TRANSACTION  \n''')
  print('''1-PIN CHANGE         2-BALANCE ENQUIRY\n
                    3-CASH WINDRAWL  \n''')
  h=int(input())
  account()
  select(h)
  if c==0:
   continue
  print(''' \n YOUR TRANSACTION HAS BEEN COMPLETED SUCCESSFULLY\n
WOULD YOU LIKE TO MAKE ANOTHER TRANSACTION ?\n yes\nno\n''')
  e=input()
  if e=='yes':
   continue
  else:
   print('''\n     THANK YOU FOR CHOOSING OUR ATM    ''')
   sys.exit()
      
         

             
      
  
      
