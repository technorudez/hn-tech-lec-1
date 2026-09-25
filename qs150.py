"""E-commerce sample data as list-of-dictionaries (converted from list-of-lists)."""

# product: product_id, code, name, price, category, brand, stock
product = [
    {'product_id': 1, 'code': 'P001', 'name': 'Dell Inspiron 15', 'price': 65000, 'category': 'Laptop', 'brand': 'Dell', 'stock': 25},
    {'product_id': 2, 'code': 'P002', 'name': 'HP Pavilion 14', 'price': 58000, 'category': 'Laptop', 'brand': 'HP', 'stock': 18},
    {'product_id': 3, 'code': 'P003', 'name': 'Lenovo IdeaPad Slim 3', 'price': 52000, 'category': 'Laptop', 'brand': 'Lenovo', 'stock': 30},
    {'product_id': 4, 'code': 'P004', 'name': 'Logitech MX Master 3S', 'price': 8500, 'category': 'Mouse', 'brand': 'Logitech', 'stock': 50},
    {'product_id': 5, 'code': 'P005', 'name': 'Logitech K380 Keyboard', 'price': 3200, 'category': 'Keyboard', 'brand': 'Logitech', 'stock': 70},
    {'product_id': 6, 'code': 'P006', 'name': 'Sony WH-1000XM5', 'price': 29999, 'category': 'Headphone', 'brand': 'Sony', 'stock': 22},
    {'product_id': 7, 'code': 'P007', 'name': 'Samsung 27 Monitor', 'price': 18500, 'category': 'Monitor', 'brand': 'Samsung', 'stock': 15},
    {'product_id': 8, 'code': 'P008', 'name': 'Apple iPhone 15', 'price': 69900, 'category': 'Mobile', 'brand': 'Apple', 'stock': 12},
    {'product_id': 9, 'code': 'P009', 'name': 'Samsung Galaxy S24', 'price': 74999, 'category': 'Mobile', 'brand': 'Samsung', 'stock': 20},
    {'product_id': 10, 'code': 'P010', 'name': 'Mi Power Bank 20000', 'price': 2200, 'category': 'Accessories', 'brand': 'Mi', 'stock': 80},
    {'product_id': 11, 'code': 'P011', 'name': 'TP-Link WiFi Router', 'price': 3400, 'category': 'Networking', 'brand': 'TP-Link', 'stock': 45},
    {'product_id': 12, 'code': 'P012', 'name': 'Amazon Echo Dot', 'price': 5500, 'category': 'Smart Home', 'brand': 'Amazon', 'stock': 35},
]

# customer: customer_id, name, phone, city, state, gender, status
customer = [
    {'customer_id': 1, 'name': 'Vijay Prajapati', 'phone': 9173026598, 'city': 'Ahmedabad', 'state': 'Gujarat', 'gender': 'Male', 'status': 'Active'},
    {'customer_id': 2, 'name': 'Raam Patel', 'phone': 9173026590, 'city': 'Surat', 'state': 'Gujarat', 'gender': 'Male', 'status': 'Active'},
    {'customer_id': 3, 'name': 'Shiva Shah', 'phone': 9173026599, 'city': 'Ahmedabad', 'state': 'Gujarat', 'gender': 'Male', 'status': 'Active'},
    {'customer_id': 4, 'name': 'Radha Joshi', 'phone': 9173026592, 'city': 'Ahmedabad', 'state': 'Gujarat', 'gender': 'Female', 'status': 'Active'},
    {'customer_id': 5, 'name': 'Amit Mehta', 'phone': 9876543210, 'city': 'Vadodara', 'state': 'Gujarat', 'gender': 'Male', 'status': 'Active'},
    {'customer_id': 6, 'name': 'Neha Patel', 'phone': 9876543211, 'city': 'Rajkot', 'state': 'Gujarat', 'gender': 'Female', 'status': 'Active'},
    {'customer_id': 7, 'name': 'Karan Desai', 'phone': 9876543212, 'city': 'Mumbai', 'state': 'Maharashtra', 'gender': 'Male', 'status': 'Active'},
    {'customer_id': 8, 'name': 'Priya Shah', 'phone': 9876543213, 'city': 'Pune', 'state': 'Maharashtra', 'gender': 'Female', 'status': 'Active'},
    {'customer_id': 9, 'name': 'Rohit Verma', 'phone': 9876543214, 'city': 'Delhi', 'state': 'Delhi', 'gender': 'Male', 'status': 'Inactive'},
    {'customer_id': 10, 'name': 'Anjali Mehta', 'phone': 9876543215, 'city': 'Jaipur', 'state': 'Rajasthan', 'gender': 'Female', 'status': 'Active'},
]

# customer_address: address_id, customer_id, type, street, city, state, pincode
customer_address = [
    {'address_id': 1, 'customer_id': 1, 'type': 'Home', 'street': '12 SG Highway', 'city': 'Ahmedabad', 'state': 'Gujarat', 'pincode': 380054},
    {'address_id': 2, 'customer_id': 1, 'type': 'Office', 'street': '45 Prahladnagar', 'city': 'Ahmedabad', 'state': 'Gujarat', 'pincode': 380015},
    {'address_id': 3, 'customer_id': 2, 'type': 'Home', 'street': '21 Adajan Road', 'city': 'Surat', 'state': 'Gujarat', 'pincode': 395009},
    {'address_id': 4, 'customer_id': 3, 'type': 'Home', 'street': '18 Navrangpura', 'city': 'Ahmedabad', 'state': 'Gujarat', 'pincode': 380009},
    {'address_id': 5, 'customer_id': 4, 'type': 'Home', 'street': '33 Satellite Road', 'city': 'Ahmedabad', 'state': 'Gujarat', 'pincode': 380015},
    {'address_id': 6, 'customer_id': 5, 'type': 'Home', 'street': '10 Alkapuri', 'city': 'Vadodara', 'state': 'Gujarat', 'pincode': 390007},
    {'address_id': 7, 'customer_id': 6, 'type': 'Home', 'street': '25 Kalawad Road', 'city': 'Rajkot', 'state': 'Gujarat', 'pincode': 360005},
    {'address_id': 8, 'customer_id': 7, 'type': 'Home', 'street': '55 Andheri East', 'city': 'Mumbai', 'state': 'Maharashtra', 'pincode': 400069},
    {'address_id': 9, 'customer_id': 8, 'type': 'Home', 'street': '22 Hinjewadi Road', 'city': 'Pune', 'state': 'Maharashtra', 'pincode': 411057},
    {'address_id': 10, 'customer_id': 9, 'type': 'Home', 'street': '77 Rohini Sector 7', 'city': 'Delhi', 'state': 'Delhi', 'pincode': 110085},
    {'address_id': 11, 'customer_id': 10, 'type': 'Home', 'street': '14 Malviya Nagar', 'city': 'Jaipur', 'state': 'Rajasthan', 'pincode': 302017},
]

# order: order_id, code, order_date, total_amount, status, customer_id
order = [
    {'order_id': 1, 'code': 'ORD001', 'order_date': '2026-08-01', 'total_amount': 80300, 'status': 'Delivered', 'customer_id': 1},
    {'order_id': 2, 'code': 'ORD002', 'order_date': '2026-08-02', 'total_amount': 11700, 'status': 'Delivered', 'customer_id': 2},
    {'order_id': 3, 'code': 'ORD003', 'order_date': '2026-08-03', 'total_amount': 29999, 'status': 'Shipped', 'customer_id': 3},
    {'order_id': 4, 'code': 'ORD004', 'order_date': '2026-08-04', 'total_amount': 69900, 'status': 'Pending', 'customer_id': 4},
    {'order_id': 5, 'code': 'ORD005', 'order_date': '2026-08-05', 'total_amount': 9200, 'status': 'Delivered', 'customer_id': 1},
    {'order_id': 6, 'code': 'ORD006', 'order_date': '2026-08-06', 'total_amount': 74999, 'status': 'Delivered', 'customer_id': 5},
    {'order_id': 7, 'code': 'ORD007', 'order_date': '2026-08-07', 'total_amount': 21700, 'status': 'Shipped', 'customer_id': 6},
    {'order_id': 8, 'code': 'ORD008', 'order_date': '2026-08-08', 'total_amount': 61500, 'status': 'Pending', 'customer_id': 7},
    {'order_id': 9, 'code': 'ORD009', 'order_date': '2026-08-09', 'total_amount': 32200, 'status': 'Delivered', 'customer_id': 8},
    {'order_id': 10, 'code': 'ORD010', 'order_date': '2026-08-10', 'total_amount': 5500, 'status': 'Cancelled', 'customer_id': 9},
    {'order_id': 11, 'code': 'ORD011', 'order_date': '2026-08-11', 'total_amount': 86800, 'status': 'Delivered', 'customer_id': 10},
    {'order_id': 12, 'code': 'ORD012', 'order_date': '2026-08-12', 'total_amount': 11700, 'status': 'Processing', 'customer_id': 2},
    {'order_id': 13, 'code': 'ORD013', 'order_date': '2026-08-13', 'total_amount': 75000, 'status': 'Delivered', 'customer_id': 1},
    {'order_id': 14, 'code': 'ORD014', 'order_date': '2026-08-14', 'total_amount': 18500, 'status': 'Shipped', 'customer_id': 3},
    {'order_id': 15, 'code': 'ORD015', 'order_date': '2026-08-15', 'total_amount': 29999, 'status': 'Delivered', 'customer_id': 4},
]

# order_item: item_id, order_id, product_id, unit_price, qty, line_total
order_item = [
    {'item_id': 1, 'order_id': 1, 'product_id': 1, 'unit_price': 65000, 'qty': 1, 'line_total': 65000,'customer_id': 1},
    {'item_id': 2, 'order_id': 1, 'product_id': 4, 'unit_price': 8500, 'qty': 1, 'line_total': 8500,'customer_id': 1},
    {'item_id': 3, 'order_id': 1, 'product_id': 5, 'unit_price': 3200, 'qty': 2, 'line_total': 6400,'customer_id': 1},
    
    {'item_id': 4, 'order_id': 2, 'product_id': 4, 'unit_price': 8500, 'qty': 1, 'line_total': 8500,'customer_id': 2},
    {'item_id': 5, 'order_id': 2, 'product_id': 5, 'unit_price': 3200, 'qty': 1, 'line_total': 3200,'customer_id': 2},
    
    {'item_id': 6, 'order_id': 3, 'product_id': 6, 'unit_price': 29999, 'qty': 1, 'line_total': 29999,'customer_id': 3},
    
    {'item_id': 7, 'order_id': 4, 'product_id': 8, 'unit_price': 69900, 'qty': 1, 'line_total': 69900,'customer_id': 4},
    
    {'item_id': 8, 'order_id': 5, 'product_id': 7, 'unit_price': 18500, 'qty': 1, 'line_total': 18500,'customer_id': 1},
    {'item_id': 9, 'order_id': 5, 'product_id': 4, 'unit_price': 8500, 'qty': 1, 'line_total': 8500,'customer_id': 1},
    
    {'item_id': 10, 'order_id': 6, 'product_id': 9, 'unit_price': 74999, 'qty': 1, 'line_total': 74999,'customer_id': 5},
    
    {'item_id': 11, 'order_id': 7, 'product_id': 7, 'unit_price': 18500, 'qty': 1, 'line_total': 18500,'customer_id': 6},
    {'item_id': 12, 'order_id': 7, 'product_id': 10, 'unit_price': 2200, 'qty': 1, 'line_total': 2200,'customer_id':6 },
    {'item_id': 13, 'order_id': 7, 'product_id': 5, 'unit_price': 3200, 'qty': 1, 'line_total': 3200,'customer_id':6},
    
    {'item_id': 14, 'order_id': 8, 'product_id': 2, 'unit_price': 58000, 'qty': 1, 'line_total': 58000,'customer_id':7},
    {'item_id': 15, 'order_id': 8, 'product_id': 5, 'unit_price': 3200, 'qty': 1, 'line_total': 3200,'customer_id':7},
    
    {'item_id': 16, 'order_id': 9, 'product_id': 6, 'unit_price': 29999, 'qty': 1, 'line_total': 29999,'customer_id':8},
    {'item_id': 17, 'order_id': 9, 'product_id': 10, 'unit_price': 2200, 'qty': 1, 'line_total': 2200,'customer_id':8},
    
    {'item_id': 18, 'order_id': 10, 'product_id': 12, 'unit_price': 5500, 'qty': 1, 'line_total': 5500,'customer_id':9},
    
    {'item_id': 19, 'order_id': 11, 'product_id': 3, 'unit_price': 52000, 'qty': 1, 'line_total': 52000,'customer_id':10},
    {'item_id': 20, 'order_id': 11, 'product_id': 7, 'unit_price': 18500, 'qty': 1, 'line_total': 18500,'customer_id':10},
    {'item_id': 21, 'order_id': 11, 'product_id': 11, 'unit_price': 3400, 'qty': 1, 'line_total': 3400,'customer_id':10},
    {'item_id': 22, 'order_id': 11, 'product_id': 5, 'unit_price': 3200, 'qty': 1, 'line_total': 3200,'customer_id':10},
    
    {'item_id': 23, 'order_id': 12, 'product_id': 11, 'unit_price': 3400, 'qty': 1, 'line_total': 3400,'customer_id':2},
    {'item_id': 24, 'order_id': 12, 'product_id': 12, 'unit_price': 5500, 'qty': 1, 'line_total': 5500,'customer_id':2},
    {'item_id': 25, 'order_id': 12, 'product_id': 5, 'unit_price': 3200, 'qty': 1, 'line_total': 3200,'customer_id':2},
    
    {'item_id': 26, 'order_id': 13, 'product_id': 2, 'unit_price': 58000, 'qty': 1, 'line_total': 58000,'customer_id':1},
    {'item_id': 27, 'order_id': 13, 'product_id': 6, 'unit_price': 29999, 'qty': 1, 'line_total': 29999,'customer_id':1},
    {'item_id': 28, 'order_id': 13, 'product_id': 10, 'unit_price': 2200, 'qty': 1, 'line_total': 2200,'customer_id':1},
    
    {'item_id': 29, 'order_id': 14, 'product_id': 7, 'unit_price': 18500, 'qty': 1, 'line_total': 18500,'customer_id':3},
    
    {'item_id': 30, 'order_id': 15, 'product_id': 6, 'unit_price': 29999, 'qty': 1, 'line_total': 29999,'customer_id':4},
]

# payment: payment_id, order_id, amount, method, status
payment = [
    {'payment_id': 1, 'order_id': 1, 'amount': 80300, 'method': 'UPI', 'status': 'Success'},
    {'payment_id': 2, 'order_id': 2, 'amount': 11700, 'method': 'Credit Card', 'status': 'Success'},
    {'payment_id': 3, 'order_id': 3, 'amount': 29999, 'method': 'UPI', 'status': 'Success'},
    {'payment_id': 4, 'order_id': 4, 'amount': 69900, 'method': 'Cash on Delivery', 'status': 'Pending'},
    {'payment_id': 5, 'order_id': 5, 'amount': 27000, 'method': 'Debit Card', 'status': 'Success'},
    {'payment_id': 6, 'order_id': 6, 'amount': 74999, 'method': 'UPI', 'status': 'Success'},
    {'payment_id': 7, 'order_id': 7, 'amount': 23900, 'method': 'Credit Card', 'status': 'Success'},
    {'payment_id': 8, 'order_id': 8, 'amount': 61200, 'method': 'UPI', 'status': 'Pending'},
    {'payment_id': 9, 'order_id': 9, 'amount': 32199, 'method': 'Debit Card', 'status': 'Success'},
    {'payment_id': 10, 'order_id': 10, 'amount': 5500, 'method': 'UPI', 'status': 'Failed'},
    {'payment_id': 11, 'order_id': 11, 'amount': 77100, 'method': 'Credit Card', 'status': 'Success'},
    {'payment_id': 12, 'order_id': 12, 'amount': 12100, 'method': 'UPI', 'status': 'Pending'},
    {'payment_id': 13, 'order_id': 13, 'amount': 90199, 'method': 'UPI', 'status': 'Success'},
    {'payment_id': 14, 'order_id': 14, 'amount': 18500, 'method': 'Cash on Delivery', 'status': 'Pending'},
    {'payment_id': 15, 'order_id': 15, 'amount': 29999, 'method': 'Credit Card', 'status': 'Success'},
]

# review: review_id, customer_id, product_id, rating, comment
review = [
    {'review_id': 1, 'customer_id': 1, 'product_id': 1, 'rating': 5, 'comment': 'Excellent laptop, very fast'},
    {'review_id': 2, 'customer_id': 1, 'product_id': 4, 'rating': 5, 'comment': 'Mouse quality is excellent'},
    {'review_id': 3, 'customer_id': 2, 'product_id': 4, 'rating': 4, 'comment': 'Very comfortable mouse'},
    {'review_id': 4, 'customer_id': 3, 'product_id': 6, 'rating': 5, 'comment': 'Best headphones'},
    {'review_id': 5, 'customer_id': 4, 'product_id': 8, 'rating': 5, 'comment': 'Amazing iPhone'},
    {'review_id': 6, 'customer_id': 1, 'product_id': 7, 'rating': 4, 'comment': 'Good monitor'},
    {'review_id': 7, 'customer_id': 5, 'product_id': 9, 'rating': 5, 'comment': 'Excellent phone'},
    {'review_id': 8, 'customer_id': 6, 'product_id': 10, 'rating': 4, 'comment': 'Good power bank'},
    {'review_id': 9, 'customer_id': 7, 'product_id': 2, 'rating': 4, 'comment': 'Good laptop'},
    {'review_id': 10, 'customer_id': 8, 'product_id': 6, 'rating': 5, 'comment': 'Sound quality is amazing'},
    {'review_id': 11, 'customer_id': 10, 'product_id': 3, 'rating': 4, 'comment': 'Good laptop for daily work'},
    {'review_id': 12, 'customer_id': 1, 'product_id': 2, 'rating': 5, 'comment': 'HP laptop is very good'},
]

# coupon: coupon_id, code, value, type, status
coupon = [
    {'coupon_id': 1, 'code': 'WELCOME10', 'value': 10, 'type': 'Percentage', 'status': 'Active'},
    {'coupon_id': 2, 'code': 'NEWUSER500', 'value': 500, 'type': 'Flat', 'status': 'Active'},
    {'coupon_id': 3, 'code': 'LAPTOP15', 'value': 15, 'type': 'Percentage', 'status': 'Active'},
    {'coupon_id': 4, 'code': 'FESTIVE20', 'value': 20, 'type': 'Percentage', 'status': 'Expired'},
    {'coupon_id': 5, 'code': 'SAVE1000', 'value': 1000, 'type': 'Flat', 'status': 'Active'},
]

# order_coupon: id, order_id, coupon_code, discount_amount
order_coupon = [
    {'id': 1, 'order_id': 1, 'coupon_code': 'WELCOME10', 'discount_amount': 8030},
    {'id': 2, 'order_id': 2, 'coupon_code': 'NEWUSER500', 'discount_amount': 500},
    {'id': 3, 'order_id': 4, 'coupon_code': 'LAPTOP15', 'discount_amount': 10485},
    {'id': 4, 'order_id': 5, 'coupon_code': 'WELCOME10', 'discount_amount': 2700},
    {'id': 5, 'order_id': 8, 'coupon_code': 'LAPTOP15', 'discount_amount': 9180},
    {'id': 6, 'order_id': 13, 'coupon_code': 'WELCOME10', 'discount_amount': 9020},
]

# shipping: shipping_id, order_id, address_id, courier, tracking_no, status
shipping = [
    {'shipping_id': 1, 'order_id': 1, 'address_id': 1, 'courier': 'Delhivery', 'tracking_no': 'TRK001', 'status': 'Delivered'},
    {'shipping_id': 2, 'order_id': 2, 'address_id': 3, 'courier': 'BlueDart', 'tracking_no': 'TRK002', 'status': 'Delivered'},
    {'shipping_id': 3, 'order_id': 3, 'address_id': 4, 'courier': 'DTDC', 'tracking_no': 'TRK003', 'status': 'Shipped'},
    {'shipping_id': 4, 'order_id': 4, 'address_id': 5, 'courier': 'Delhivery', 'tracking_no': 'TRK004', 'status': 'Pending'},
    {'shipping_id': 5, 'order_id': 5, 'address_id': 1, 'courier': 'Ecom Express', 'tracking_no': 'TRK005', 'status': 'Delivered'},
    {'shipping_id': 6, 'order_id': 6, 'address_id': 6, 'courier': 'BlueDart', 'tracking_no': 'TRK006', 'status': 'Delivered'},
    {'shipping_id': 7, 'order_id': 7, 'address_id': 7, 'courier': 'Delhivery', 'tracking_no': 'TRK007', 'status': 'Shipped'},
    {'shipping_id': 8, 'order_id': 8, 'address_id': 8, 'courier': 'BlueDart', 'tracking_no': 'TRK008', 'status': 'Pending'},
    {'shipping_id': 9, 'order_id': 9, 'address_id': 9, 'courier': 'DTDC', 'tracking_no': 'TRK009', 'status': 'Delivered'},
    {'shipping_id': 10, 'order_id': 10, 'address_id': 10, 'courier': 'Delhivery', 'tracking_no': 'TRK010', 'status': 'Cancelled'},
    {'shipping_id': 11, 'order_id': 11, 'address_id': 11, 'courier': 'BlueDart', 'tracking_no': 'TRK011', 'status': 'Delivered'},
    {'shipping_id': 12, 'order_id': 12, 'address_id': 3, 'courier': 'DTDC', 'tracking_no': 'TRK012', 'status': 'Processing'},
    {'shipping_id': 13, 'order_id': 13, 'address_id': 2, 'courier': 'Delhivery', 'tracking_no': 'TRK013', 'status': 'Delivered'},
    {'shipping_id': 14, 'order_id': 14, 'address_id': 4, 'courier': 'BlueDart', 'tracking_no': 'TRK014', 'status': 'Shipped'},
    {'shipping_id': 15, 'order_id': 15, 'address_id': 5, 'courier': 'DTDC', 'tracking_no': 'TRK015', 'status': 'Delivered'},
]


# 1.
# for i in product:
#     print(i)
#2.
# for i in product:i
#     print(i[2])
#3.
# for i in product:
#     print(i[3])
#4.   
# for i in product:
#     if i[3]<10000:
#         print(i[3])
# #5.
# for i in customer:
#     print(i[1])
#6.
#7.
#8.
# a=0
# for i in product:
#     if i[3]>a:
#         a=i[3]
# print(a)
#9.
#10.
# a=0
# for i in product:
#    a= i[6]+a
# print(a)
#11.
#12.
#13.
#14.
#15.
#16.
#17.
#18.
#19.
#20.
#21.
# a=0
# for i in order:
#     if i[5]==1:
#         a=a+1
# print(a)
#22
# for i in order:
#     if i[5]==1:
#         print(i[1])
#23
#24 doubt 
#25 see q 39
#26.
# a=0
# for i  in order_item:
#     if i[1]==1:
#         a=a+1
# print(a)
#27.
# static doubt
#28.
# a=0
# for i in order_item:
#     if i[1]==1:
#         a=i[4]+a
# print('vijay ke product quanity:',a)
#29.
#30. doubt
# a=0
# for i in order_item:
#     if 
31
# for i in customer:
#     if i['name']=='Vijay Prajapati':
#         cid=i['customer_id']#cid=1
        
#         for j in order:
#             if j['customer_id']==cid:
                
#                 for k in order_item:
#                     if k['order_id']==j['order_id']:

#                         for p in product:
#                             if p['product_id']==k['product_id']:
#                                 print(p['name'])
                                #jitni baar index milegi utni baar check krega kyuki no break
# 32
# a=0
# for i in customer:
#     if i['name']=='Vijay Prajapati':
#         cid=i['customer_id']#cid=1
        
#         for j in order:
#             if j['customer_id']==cid:
                
#                 for k in order_item:
#                     if k['order_id']==j['order_id']:

#                         for p in product:
#                             if p['product_id']==k['product_id']:
#                                 print(p['name'])
#                                 a=a+1
#                                 #jitni baar index milegi utni baar check krega kyuki no break
# print(a)                 
# #33
# x=0
# print("Vijay ke total purchase hai:")
# for i in customer:
#     if i['name']=='Vijay Prajapati':
#         cid=i['customer_id']#cid=1
        
#         for j in order:
#             if j['customer_id']==cid:
                
#                 for k in order_item:
#                     if k['order_id']==j['order_id']:
#                         x=x+k['line_total']
#                         print(k['line_total'])
                                
#                                 #jitni baar index milegi utni baar check krega kyuki no break
# print('aur total amount hai:',x)  
#34
# for i in customer:
#     x=0
#     cid=i['customer_id']#cid=1
        
#     for j in order:
#         if j['customer_id']==cid:
                
#             for k in order_item:
#                 if k['order_id']==j['order_id']:
#                     x=x+k['line_total']
#     print("customer id", cid ,"ka total purchase hai:",x)
# 36. Sabse kam paisa spend karne wala customer find karo. 
# smallest=999999999999999999999999999999
# smallest_name=0
# for i in customer:
#     x=0
#     cid=i['customer_id']#cid=1
#     for j in order:
#         if j['customer_id']==cid:
                
#             for k in order_item:
#                 if k['order_id']==j['order_id']:
#                     x=x+k['line_total']

#     if x<smallest:
#         smallest=x
#         smallest_name=i['name']
    
# print(smallest,smallest_name)
# 37. ₹50,000 se zyada spend karne wale customers find karo
# for i in customer:
#     x=0
#     cid=i['customer_id']#cid=1
#     for j in order:
#         if j['customer_id']==cid:
                
#             for k in order_item:
#                 if k['order_id']==j['order_id']:
#                     x=x+k['line_total']
#     if x>50000:
#         print(i['name'])
#38. Kis customer ne sabse zyada quantity of products purchase ki hai
# largestQ=0
# Lcus=0
# for i in customer:
#     x=0
#     cid=i['customer_id']#cid=1
#     for j in order:
#         if j['customer_id']==cid:
                
#             for k in order_item:
#                 if k['order_id']==j['order_id']:
#                     x=x+k['qty']
#     if x>largestQ:
#         largestQ=x
#         Lcus=i['name']
# print(largestQ,Lcus)
# 39. Har customer ka: 
#     customer_name,total_orders,total_items,total_spending,nikalo
# for i in customer:
#     orders=0
#     items=0
#     spending=0
#     cid=i['customer_id']#cid=1
#     for j in order:
#         if j['customer_id']==cid:
#             orders=orders+1
                
#             for k in order_item:
#                 if k['order_id']==j['order_id']:
#                     items=items+k['qty']
#                     spending=spending+k['line_total']
    
#     print(i['name'],'-',orders,'-',items,'-',spending)  
#40. Aisa customer find karo jisne Laptop + Headphone dono purchase kiye hain
#doubt
# for i in customer:
#     cid=i['customer_id']#cid=1
    
#     for j in order:
#         if j['customer_id']==cid:
            
#             for k in order_item:
#                 if k['order_id']==j['order_id']:
                
#                     prod=k['product_id']
#                     cid=k['customer_id']
                    
#                     for h in product:
#                         if h['product_id']==k['product_id']:
#                             if h['category']=='Laptop':
#                                 continue
#                 if  h['category']=='Headphone':
#                     print(i['name']," purchased headphones and laptop")
# 41. Har product kitni baar order hua hai
# for i in product:
#     count = 0

#     for k in order_item:
#         if k['product_id'] == i['product_id']:
#             count = count + 1

#     print(i['name'], "-", count, "times")
#42. Sabse zyada sell hone wala product find karo
# largest=0
# item=0
# for i in product:
#     count = 0

#     for k in order_item:
#         if k['product_id'] == i['product_id']:
#             count = count + 1
#     if count>largest:
#         largest=count
#         item=i['name']
# print("sabse jyada sell hua hai",item,largest)
#43smallest=999999999999999999999
#44. Product-wise total quantity sold calculate karo
#same as 42
#45. Product-wise total revenue calculate karo
# for i in product:
#     revenue = 0

#     for k in order_item:
#         if k['product_id'] == i['product_id']:
#             revenue=revenue+k['line_total']

#     print(i['name'], "-", revenue,)
#46. Kis category ne sabse zyada revenue generate kiya
#order_item mai with category daalo match karao revenue aayega
#47 doubt
#48. Aisa product find karo jo stock me available hai but abhi tak kisi ne purchase nahi kiya
#doubt
#49Aise products find karo jinka stock 20 se kam hai aur sales high hain. 
#doubt
#50. 🔥 Final Boss: ek complete e-commerce report generate karo jisme har customer ke liye: 
# Customer Name City Total Orders Total Products Purchased Total Quantity Total Spending Average Order Value
# Most Purchased Product Last Order Date Order Status Summary, 
