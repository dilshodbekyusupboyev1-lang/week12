stock = {"green": 4, "black": 4, "herbal": 3, "fruit": 6}
def read_amount(text):
    cleantext=text.strip()
    if not cleantext.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(cleantext)
    if amount < 1 or amount>6:
        raise ValueError("amount must be from 1 to 6")
    return amount
def sell(stock, tea, amount):
    available = stock[tea]
    if available < amount:
        x=available
        raise ValueError(f"only {x} left")
    stock[tea] = available - amount
def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'tea: amount'")
    tea_part, amount_part = line.split(":")
    tea = tea_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, tea, amount)
    return (tea, amount)
new_stock=stock.copy()
sold={}
accepted=0
rejected=0
while True:
    line=input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        tea, amount = handle_line(new_stock, line)
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown tea {error}")
    else:
        accepted += 1
        sold[tea] = sold.get(tea, 0) + amount
        print(f"{line} -> sold")
print(f"Accepted: {accepted}")
print(f"Rejected: {rejected}")
if not sold:
    print("sold: none")
else:
    print("sold:")
    best_tea= None
    best_count=-1
    for tea_name, boxes in sold.items():
        print(f"{tea_name}: {boxes}")
        if boxes> best_count:
            best_count=boxes
            best_tea=tea_name
    print("Best seller:", best_tea)
out_of_stock = [tea_name for tea_name, boxes in new_stock.items() if boxes == 0]
if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")