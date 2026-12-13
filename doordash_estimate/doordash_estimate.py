# Estimate how much you owe someone for doordash
import math

# Percent fees
tip_percent = 0.15
sales_tax = 0.075
service_fee = 0.1

# Fixed fees
delivery_fee = 3.5
misc_fee = 0.5

print ('\n\tSometimes I join a Doordash order and my friend does not send receipts\n')
print ('\tSo I want to estimate how much to send them based on my meal price\n')
base_price = float(input('\n\tEnter how much your meal was listed for: '))
# Note: peeps can be a decimal like 2.5 if you have a situation like "2 people ordered a full meal and 1 person ordered a small side"
peeps = float(input('\n\tEnter the number of people in the order: '))

new_price = base_price * (1 + sales_tax + service_fee + tip_percent)
new_price += (delivery_fee + misc_fee) / peeps

# Estimated fees for if the person making the order has DashPass
service_fee = 0.05
delivery_fee = 0
dash_price = base_price * (1 + sales_tax + service_fee + tip_percent)
dash_price += (delivery_fee + misc_fee) / peeps

print ('\t\t>> The x1.3 rule: ${:.2f}, which rounds up to ${:.0f}.'.format(base_price*1.3, math.ceil(base_price*1.3)))
print ('\t\t>>> Regular calc: ${:.2f}, which rounds up to ${:.0f}.'.format(new_price, math.ceil(new_price)))
print ('\t\t>> DashPass calc: ${:.2f}, which rounds up to ${:.0f}.'.format(dash_price, math.ceil(dash_price)))

