import csv
import random

categories = ['Electronics', 'Clothing', 'Books', 'Home', 'Toys']
item_names = ['Alpha','Beta','Gamma','Delta','Epsilon','Zeta','Eta','Theta','Iota','Kappa']

with open('products.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['product_id','product_name','category','price','stock'])
    writer.writeheader()
    for i in range(1, 151):
        name = random.choice(item_names) + str(i)
        category = random.choice(categories)
        price = random.randint(50, 2000)
        stock = random.randint(0, 100)
        writer.writerow({
            'product_id': i,
            'product_name': name,
            'category': category,
            'price': price,
            'stock': stock
        })

print("products.csv generated with 150 rows")
