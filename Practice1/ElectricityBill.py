units = int(input("Enter the units of meter : "))

fixCharges  = 150

UnitCost = 1

if units <= 100 :
   UnitCost = units*5
elif units > 100 and units <= 200 :
   UnitCost = units*7
elif units > 200 :
   UnitCost = units*10
else:
   print("Eneter Valid Units")   


gst = (units*18)/100

totalBill = UnitCost + gst + fixCharges

print(f"Your Total bill is :{totalBill}")
          