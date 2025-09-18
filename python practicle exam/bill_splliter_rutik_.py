
analyzer = []

while True: 

 print("Welcome to Inventory List Analyzer!")



 item = input("Enter item name:\n")

 if item == 'dane':
  break

 Category = input("Enter Category:\n")

 quantity = int(input("Enter quantity:\n"))

 analyzer.append({item,Category,quantity})
 
 print("Add item success!")

 print("Add more item in list: (yes/no)")

 choose=input().lower()
  
 choose = input("Add more item(yes/no)")

 if choose != "yes":
    break
  
 if choose !="no":
   
  print("====inventroy summary====") 


print("\n========== INVENTORY SUMMARY ==========")

print("Total Different Items:", len(analyzer))

total_quantity = sum(x["quantity"] for x in analyzer)
print("Total Quantity in Stock:", total_quantity)

avg_quantity = total_quantity / len(analyzer)
print("Average Quantity per Item:", avg_quantity)

most_stocked = max(analyzer, key=lambda x: x["quantity"])
least_stocked = min(analyzer, key=lambda x: x["quantity"])

print("Most Stocked Item:", most_stocked["item"], "-", most_stocked["quantity"])
print("Least Stocked Item:", least_stocked["item"], "-", least_stocked["quantity"])

unique_categories = {x["category"] for x in analyzer}
print("Unique Categories:", unique_categories)

print("========== END OF REPORT ==========")


  
   