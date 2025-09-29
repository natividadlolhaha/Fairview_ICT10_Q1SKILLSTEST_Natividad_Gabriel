from js import document

menuprices = {
    "Shoyu Ramen": 199.00,
    "Miso Ramen": 220.00,
    "Pork Tonkotsu Ramen": 250.00,
    "Spicy Ramen": 230.00,
    "Tantanmen": 180.00,
}

def confirmorder (event):
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    phonenumber = document.getElementById("phonenumber").value

    order_items = []
    for item in menuprices.keys():
        checkbox_id = item.lower().replace(" ", "")
        checkbox = document.getElementById(checkbox_id)
        if checkbox and checkbox.checked:
            order_items.append(item)

    total = sum(menuprices[item] for item in order_items)

    items_text = "\n".join([f"- {item} (₱{menuprices[item]:.2f})" for item in order_items]) if order_items else "No items selected." #line 16 to line 25 maam i asked cgatgpt for help cuz i genuinely didnt know how to code the calculating po maam mybad

    profile = f"""
Customer Details
Name\t: {name}
Address\t: {address}
Phone\t: {phonenumber}

Order Summary:
{items_text}

Total: ₱{total:.2f}
"""
    
    document.getElementById("output").innerText = profile
