BANK_DB = {
    "123456789": { # Account ID
        "PIN": "1234",
        "Balance": 1500.00
    },
    "987654321": {
        "PIN": "5678",
        "Balance": 25.50
    }
}
ATM_CONFIG = {
    "Max_Withdrawal_Limit": 500.00
}
def read_card(card_number):
    print("...Card inserted and read successfully.")
    return True, card_number
def dispense_cash(amount):
    print(f"\n**Dispensing cash: ${amount}**")
    return True
def eject_card(card_number):
    print(f"\n**Please take your card ({card_number}).** Thank you for banking with us.")
def log_transaction(account_id, type, amount):
    print(f"[LOG] Transaction logged: {type} of ${amount} for account {account_id}")
def print_receipt(account_id, amount, new_balance):
    print("\n--- RECEIPT ---")
    print(f"Account ID: {account_id}")
    print(f"Transaction: Withdrawal")
    print(f"Amount: ${amount}")
    print(f"New Balance: ${new_balance:}")
    print("---------------")
def atm_withdrawal_process(card_number):
    requested_amount = int(input('enter amount'))
    print("\n--- ATM Withdrawal Process Started ---")
    print("Welcome. Please insert your card.")
    # 1. READ CARD
    success, account_id = read_card(card_number)
    if success and account_id in BANK_DB:    
        # 2. GET PIN AND AUTHENTICATE
        pin = input("Enter your 4-digit PIN: ") 
        if pin == BANK_DB[account_id]["PIN"]:
            print("PIN accepted. Transaction Type: Withdrawal selected.")
            current_balance = BANK_DB[account_id]["Balance"]
            # 3. CHECK FUNDS
            if requested_amount > current_balance:
                print(f"Error: Insufficient funds. Current Balance: ${current_balance}")
                eject_card(card_number)
                return "FAILURE"     
            # 4. CHECK ATM LIMIT
            elif requested_amount > ATM_CONFIG["Max_Withdrawal_Limit"]:
                print(f"Error: Requested amount (${requested_amount}) exceeds ATM limit (${ATM_CONFIG['Max_Withdrawal_Limit']}).")
                eject_card(card_number)
                return "FAILURE"   
            # 5. PROCESS TRANSACTION
            else:
                new_balance = current_balance - requested_amount
                # Update Database, Dispense Cash, Log Transaction
                BANK_DB[account_id]["Balance"] = new_balance # Database update
                dispense_cash(requested_amount)
                log_transaction(account_id, "Withdrawal", requested_amount)
                print(f"Please take your cash: ${requested_amount}")
                # 6. RECEIPT
                receipt_choice = input("Do you want a receipt? (Y/N): ").upper()
                if receipt_choice == "Y":
                    print_receipt(account_id, requested_amount, new_balance)
                # 7. EJECT CARD
                eject_card(card_number)
                return "SUCCESS"
        else:
            print("Error: Invalid PIN.")
            eject_card(card_number)
            return "FAILURE"
    else:
        print("Error: Card read failed or account not found.")
        return "FAILURE"
# --- EXAMPLE USAGE ---
# Example 1: Successful Withdrawal
print("--- TEST CASE 1: SUCCESSFUL WITHDRAWAL ---")
atm_withdrawal_process(card_number="123456789")
# Example 2: Insufficient Funds
print("\n" + "="*50 + "\n")
print("--- TEST CASE 2: INSUFFICIENT FUNDS ---")
atm_withdrawal_process(card_number="987654321")