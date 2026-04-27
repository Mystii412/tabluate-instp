import json
from tabulate import tabulate

with open('data.json', 'r') as file:
    data = json.load(file)  


hi = []


#{'Customers': data['customers'][0]['name'], 'Item': data['products'][0]['name'], 'Price': data['products'][0]['price'], 'Purchased Price': data['products'][0]['price'] * data['customers'][0]['orders'][0]}

yea = 0


for customer in data['customers']:
    subtotal = 0

    c0 = customer['orders'][0]
    c1 = customer['orders'][1]
    c2 = customer['orders'][2]
    c3 = customer['orders'][3]
    l = 0
    for i in range(len(data['products'])):

        hi.append({'Item': data['products'][i]['name'], 'Price': data['products'][i]['price'], 'Purchased Price': data['products'][i]['price'] * data['customers'][yea]['orders'][i], 'Cost to produce': data['products'][i]['costToProduce'], 'Total Item Profit' : (data['products'][i]['price'] - data['products'][i]['costToProduce']) * data['customers'][yea]['orders'][i], 'Total Item Price': data['products'][i]['costToProduce'] * data['customers'][yea]['orders'][i]})
        subtotal += data['products'][i]['costToProduce'] * data['customers'][yea]['orders'][i]
        i += 1
    print(data['customers'][yea]['name'])
    print('-' * 26)
    print(tabulate(hi, headers= 'keys'))
    print(subtotal)
    print(f'Tax : {subtotal * 0.06}')
    print(f'Processing fee: {data['customers'][yea]['processingFee']}')
    print(f'Total: {subtotal + (subtotal * 0.06) + data['customers'][yea]['processingFee']}')
    print()


    hi = []
    yea += 1