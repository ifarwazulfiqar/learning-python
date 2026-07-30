#printing total_cost in shopping cart
prices=[10,20,30]
total_cost=0
#for i in range(0,3):
#for i in range(0, len(prices),1):
for i in range(0, len(prices),): #imp - range function
    total_cost+=prices[i]
print(f'Total cost = {total_cost}')
print("--------------------------------")
#2nd method
total_cost=0
for price in prices:
    total_cost+=price
print(f"Total cost = {total_cost}")
