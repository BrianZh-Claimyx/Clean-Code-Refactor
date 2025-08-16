TAX_RATE = 0.07

def checkout(input_array):
    order_array = []
    for item in input_array:
        order_array.append(item)
        item["total"] = calculate_item_total(item) 
    
    subtotal = calculate_cart_total(order_array)
    print_receipt(order_array, subtotal)

def calculate_item_total(item):
    return item["price"] * item["quantity"]

def calculate_cart_total(order_array):
    return sum(item['total'] for item in order_array)

def print_receipt(order_array, subtotal):
    for item in order_array:
        print(f'Item: \"{item['name']}\" Cost: {item["total"]:.2f}')
    print(f'TOTAL: {subtotal:.2f}')
    print(f'With tax: {subtotal * (1 + TAX_RATE):.2f}')

def main():
    input = [{"name": "apple", "price": 1.2, "quantity": 10},
         {"name": "banana", "price": 0.8, "quantity": 5}]
    
    checkout(input)

if __name__ == "__main__":
    main()