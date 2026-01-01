#Nhà hàng Whalle chickens
SM = {"bánh đa cua":"25k",
        "bánh cuốn":"20k",
        "nem chua":"3k",
        "bánh gà":"6k",
        "bánh gà phô mai":"8k",
        "khoai tây chiên":"15k",
        "khoai lang kén":"20k",
        "lạp xưởng nướng đá":"10k"}

drinks = {"trà tắc":"10k",
          "coca cola":"10k",
          "spike": "10k",
          "fanta": "10k",
          "fami":"10k",
          "milo": "10k"}

total = 0
orders = []
quantifies = 0

#Waiter code :

#Menu :

print("_______________MENU🎶_______________")
print("_____________Thức ăn🎂______________")
for thucan , giatien in SM.items():
    print(f"{thucan:20} : {giatien}")
print("_____________Đồ uống______________")
for douong , giatien in drinks.items():
    print(f"{douong:20} : {giatien}")

#Producer :

while True :
    order = input("Chọn đồ ăn (q để hủy) : ")
    if order.lower().replace(" ","") == "q":
        break
    else:
        for thucan in SM.keys():
            if thucan == order.lower():
                quantifie =  int(input("Bạn muốn mua bao nhiêu ?: "))
                giatien = int((SM.get(thucan)).replace("k", ""))*quantifie
                order = str(quantifie) + " "+ thucan + f":  {giatien}k"
                orders.append(order)
                total = total + giatien
            else : continue

while True :
    order = input("Chọn đồ uống (q để hủy) : ")
    if order.lower().replace(" ","") == "q":
        break
    else:
        for douong in drinks.keys():
            if douong == order.lower():
                quantifie =  int(input("Bạn muốn mua bao nhiêu ?: "))
                giatien = int((drinks.get(douong)).replace("k", ""))*quantifie
                order = str(quantifie) + " " + douong + f":  {giatien}k"
                orders.append(order)
                total = total + giatien
            else : continue

#Hóa đơn thanh toán

print("_____________Hóa đơn_____________")
print()
for order in orders :
    print(order)
print()
print("__________Tổng chi phí___________")
print(f"Total : {total}k")
