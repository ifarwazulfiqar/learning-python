from ecommerce.shipping import total_shipping_cost
#from ecommerce import shipping
#import ecommerce.shipping


def find_max(nums):
    maximum = nums[0]
    for num in range(len(nums)):
        if nums[num] > maximum:
            maximum = nums[num]
    print(f"Largest number = {maximum}")

#ecommerce.shipping.total_shipping_cost()
total_shipping_cost()