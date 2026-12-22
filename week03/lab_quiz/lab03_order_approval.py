print("--- Order Approval System ---\n")

# 1. Get order information from the user
customer_name = input("Enter customer name: ")
item_name = input("Enter item name: ")
quantity = int(input("Enter quantity: "))
unit_price = float(input("Enter unit price (TRY): "))
account_status = input("Is the customer account active? (yes/no): ").strip().lower()
credit_limit = float(input("Enter customer credit limit (TRY): "))

# 2. Calculate total order amount
order_total = quantity * unit_price

# 3. Apply approval rules
if quantity <= 0 or unit_price <= 0:
    status = "REJECTED"
    reason = "Quantity and unit price must be greater than zero."
elif account_status != "yes":
    status = "REJECTED"
    reason = "Customer account is not active."
elif order_total > credit_limit:
    status = "MANUAL REVIEW REQUIRED"
    reason = "Order total exceeds the customer's credit limit."
else:
    status = "APPROVED"
    reason = "Order meets all approval criteria."

# 4. Print the formatted approval summary
print("\n" + "=" * 48)
print("             ORDER APPROVAL SUMMARY")
print("=" * 48)
print(f" Customer       : {customer_name}")
print(f" Item           : {quantity}x {item_name} (@ {unit_price:.2f} TRY)")
print(f" Order Total    : {order_total:.2f} TRY")
print(f" Credit Limit   : {credit_limit:.2f} TRY")
print("-" * 48)
print(f" Status         : {status}")
print(f" Note           : {reason}")
print("=" * 48)