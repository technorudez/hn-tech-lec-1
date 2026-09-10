product = [
[1, 'P001', 'Dell Inspiron 15', 65000, 'Laptop', 'Dell', 25],
[2, 'P002', 'HP Pavilion 14', 58000, 'Laptop', 'HP', 18],
[3, 'P003', 'Lenovo IdeaPad Slim 3', 52000, 'Laptop', 'Lenovo', 30],
[4, 'P004', 'Logitech MX Master 3S', 8500, 'Mouse', 'Logitech', 50],
[5, 'P005', 'Logitech K380 Keyboard', 3200, 'Keyboard', 'Logitech', 70],
[6, 'P006', 'Sony WH-1000XM5', 29999, 'Headphone', 'Sony', 22],
[7, 'P007', 'Samsung 27 Monitor', 18500, 'Monitor', 'Samsung', 15],
[8, 'P008', 'Apple iPhone 15', 69900, 'Mobile', 'Apple', 12],
[9, 'P009', 'Samsung Galaxy S24', 74999, 'Mobile', 'Samsung', 20],
[10, 'P010', 'Mi Power Bank 20000', 2200, 'Accessories', 'Mi', 80],
[11, 'P011', 'TP-Link WiFi Router', 3400, 'Networking', 'TP-Link', 45],
[12, 'P012', 'Amazon Echo Dot', 5500, 'Smart Home', 'Amazon', 35],
]

customer = [
[1, 'Vijay Prajapati', 9173026598, 'Ahmedabad', 'Gujarat', 'Male', 'Active'],
[2, 'Raam Patel', 9173026590, 'Surat', 'Gujarat', 'Male', 'Active'],
[3, 'Shiva Shah', 9173026599, 'Ahmedabad', 'Gujarat', 'Male', 'Active'],
[4, 'Radha Joshi', 9173026592, 'Ahmedabad', 'Gujarat', 'Female', 'Active'],
[5, 'Amit Mehta', 9876543210, 'Vadodara', 'Gujarat', 'Male', 'Active'],
[6, 'Neha Patel', 9876543211, 'Rajkot', 'Gujarat', 'Female', 'Active'],
[7, 'Karan Desai', 9876543212, 'Mumbai', 'Maharashtra','Male','Active'],
[8, 'Priya Shah', 9876543213, 'Pune', 'Maharashtra','Female','Active'],
[9, 'Rohit Verma', 9876543214, 'Delhi', 'Delhi', 'Male', 'Inactive'],
[10,'Anjali Mehta', 9876543215, 'Jaipur', 'Rajasthan','Female','Active'],
]
customer_address = [
[1, 1, 'Home', '12 SG Highway', 'Ahmedabad', 'Gujarat', 380054],
[2, 1, 'Office', '45 Prahladnagar', 'Ahmedabad', 'Gujarat', 380015],
[3, 2, 'Home', '21 Adajan Road', 'Surat', 'Gujarat', 395009],
[4, 3, 'Home', '18 Navrangpura', 'Ahmedabad', 'Gujarat', 380009],
[5, 4, 'Home', '33 Satellite Road', 'Ahmedabad', 'Gujarat', 380015],
[6, 5, 'Home', '10 Alkapuri', 'Vadodara', 'Gujarat', 390007],
[7, 6, 'Home', '25 Kalawad Road', 'Rajkot', 'Gujarat', 360005],
[8, 7, 'Home', '55 Andheri East', 'Mumbai', 'Maharashtra', 400069],
[9, 8, 'Home', '22 Hinjewadi Road', 'Pune', 'Maharashtra', 411057],
[10,9, 'Home', '77 Rohini Sector 7', 'Delhi', 'Delhi', 110085],
[11,10,'Home', '14 Malviya Nagar', 'Jaipur', 'Rajasthan', 302017],
]
# lastv index customer id hai 1 mtlb vijay so ijay ne ord1,5,13 kiya hai
order = [
[1, 'ORD001', '2026-08-01', 80300, 'Delivered', 1],
[2, 'ORD002', '2026-08-02', 11700, 'Delivered', 2],
[3, 'ORD003', '2026-08-03', 29999, 'Shipped', 3],
[4, 'ORD004', '2026-08-04', 69900, 'Pending', 4],
[5, 'ORD005', '2026-08-05', 9200, 'Delivered', 1],
[6, 'ORD006', '2026-08-06', 74999, 'Delivered', 5],
[7, 'ORD007', '2026-08-07', 21700, 'Shipped', 6],
[8, 'ORD008', '2026-08-08', 61500, 'Pending', 7],
[9, 'ORD009', '2026-08-09', 32200, 'Delivered', 8],
[10, 'ORD010', '2026-08-10', 5500, 'Cancelled', 9],
[11, 'ORD011', '2026-08-11', 86800, 'Delivered', 10],
[12, 'ORD012', '2026-08-12', 11700, 'Processing', 2],
[13, 'ORD013', '2026-08-13', 75000, 'Delivered', 1],
[14, 'ORD014', '2026-08-14', 18500, 'Shipped', 3],
[15, 'ORD015', '2026-08-15', 29999, 'Delivered', 4]]

order_item = [
# ORD001 - Vijay 3 item order kiya 1 4 5 product id hai 1 1 2 quantity hai
[1, 1, 1, 65000, 1, 65000],
[2, 1, 4, 8500, 1, 8500],
[3, 1, 5, 3200, 2, 6400],
# ORD002 - Raam
[4, 2, 4, 8500, 1, 8500],
[5, 2, 5, 3200, 1, 3200],
# ORD003 - Shiva
[6, 3, 6, 29999, 1, 29999],
# ORD004 - Radha
[7, 4, 8, 69900, 1, 69900],
# ORD005 - Vijay ne firse order kiya
[8, 5, 7, 18500, 1, 18500],
[9, 5, 4, 8500, 1, 8500],
# ORD006 - Amit
[10, 6, 9, 74999, 1, 74999],
# ORD007 - Neha
[11, 7, 7, 18500, 1, 18500],
[12, 7, 10, 2200, 1, 2200],
[13, 7, 5, 3200, 1, 3200],
# ORD008 - Karan
[14, 8, 2, 58000, 1, 58000],
[15, 8, 5, 3200, 1, 3200],
# ORD009 - Priya
[16, 9, 6, 29999, 1, 29999],
[17, 9, 10, 2200, 1, 2200],
# ORD010 - Rohit
[18, 10, 12, 5500, 1, 5500],
# ORD011 - Anjali
[19, 11, 3, 52000, 1, 52000],
[20, 11, 7, 18500, 1, 18500],
[21, 11, 11, 3400, 1, 3400],
[22, 11, 5, 3200, 1, 3200],
# ORD012 - Raam
[23, 12, 11, 3400, 1, 3400],
[24, 12, 12, 5500, 1, 5500],
[25, 12, 5, 3200, 1, 3200],
# ORD013 - Vijay
[26, 13, 2, 58000, 1, 58000],
[27, 13, 6, 29999, 1, 29999],
[28, 13, 10, 2200, 1, 2200],
# ORD014 - Shiva
[29, 14, 7, 18500, 1, 18500],
# ORD015 - Radha
[30, 15, 6, 29999, 1, 29999],
]

payment = [
[1, 1, 80300, 'UPI', 'Success'],
[2, 2, 11700, 'Credit Card', 'Success'],
[3, 3, 29999, 'UPI', 'Success'],
[4, 4, 69900, 'Cash on Delivery', 'Pending'],
[5, 5, 27000, 'Debit Card', 'Success'],
[6, 6, 74999, 'UPI', 'Success'],
[7, 7, 23900, 'Credit Card', 'Success'],
[8, 8, 61200, 'UPI', 'Pending'],
[9, 9, 32199, 'Debit Card', 'Success'],
[10, 10,5500, 'UPI', 'Failed'],
[11, 11,77100, 'Credit Card', 'Success'],
[12, 12,12100, 'UPI', 'Pending'],
[13, 13,90199, 'UPI', 'Success'],
[14, 14,18500, 'Cash on Delivery', 'Pending'],
[15, 15,29999, 'Credit Card', 'Success']]

review = [
[1, 1, 1, 5, 'Excellent laptop, very fast'],
[2, 1, 4, 5, 'Mouse quality is excellent'],
[3, 2, 4, 4, 'Very comfortable mouse'],
[4, 3, 6, 5, 'Best headphones'],
[5, 4, 8, 5, 'Amazing iPhone'],
[6, 1, 7, 4, 'Good monitor'],
[7, 5, 9, 5, 'Excellent phone'],
[8, 6, 10, 4, 'Good power bank'],
[9, 7, 2, 4, 'Good laptop'],
[10,8, 6, 5, 'Sound quality is amazing'],
[11,10,3, 4, 'Good laptop for daily work'],
[12,1, 2, 5, 'HP laptop is very good'],]

coupon = [
[1, 'WELCOME10', 10, 'Percentage', 'Active'],
[2, 'NEWUSER500', 500, 'Flat', 'Active'],
[3, 'LAPTOP15', 15, 'Percentage', 'Active'],
[4, 'FESTIVE20', 20, 'Percentage', 'Expired'],
[5, 'SAVE1000', 1000, 'Flat', 'Active'],
]

order_coupon = [
[1, 1, 'WELCOME10', 8030],
[2, 2, 'NEWUSER500', 500],
[3, 4, 'LAPTOP15', 10485],
[4, 5, 'WELCOME10', 2700],
[5, 8, 'LAPTOP15', 9180],
[6, 13, 'WELCOME10', 9020]]

shipping = [
[1, 1, 1, 'Delhivery', 'TRK001', 'Delivered'],
[2, 2, 3, 'BlueDart', 'TRK002', 'Delivered'],
[3, 3, 4, 'DTDC', 'TRK003', 'Shipped'],
[4, 4, 5, 'Delhivery', 'TRK004', 'Pending'],
[5, 5, 1, 'Ecom Express','TRK005','Delivered'],
[6, 6, 6, 'BlueDart', 'TRK006', 'Delivered'],
[7, 7, 7, 'Delhivery', 'TRK007', 'Shipped'],
[8, 8, 8, 'BlueDart', 'TRK008', 'Pending'],
[9, 9, 9, 'DTDC', 'TRK009', 'Delivered'],
[10,10,10,'Delhivery', 'TRK010', 'Cancelled'],
[11,11,11,'BlueDart', 'TRK011', 'Delivered'],
[12,12,3, 'DTDC', 'TRK012', 'Processing'],
[13,13,2, 'Delhivery', 'TRK013', 'Delivered'],
[14,14,4, 'BlueDart', 'TRK014', 'Shipped'],
[15,15,5, 'DTDC', 'TRK015', 'Delivered']]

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
#25 doubt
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

