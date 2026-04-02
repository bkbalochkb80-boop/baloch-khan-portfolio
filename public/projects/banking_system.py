
import random
import datetime
import time
import os
import sys

# ================================================================
#                     TERMINAL COLOR CODES
# ================================================================

RED     = "\033[91m"
GREEN   = "\033[92m"
YELLOW  = "\033[93m"
BLUE    = "\033[94m"
MAGENTA = "\033[95m"
CYAN    = "\033[96m"
WHITE   = "\033[97m"
BOLD    = "\033[1m"
RESET   = "\033[0m"

# ================================================================
#                     BANK CONFIGURATION
# ================================================================

BANK_NAME         = "BANK OF BALOCHISTAN"
BANK_SHORT        = "BOB"
BANK_SLOGAN       = "Serving Balochistan with Pride"
BANK_ADDRESS      = "Main Quetta Road, Quetta, Balochistan"
BANK_PHONE        = "03174736611"
BANK_EMAIL        = "info@bankofbalochistan.pk"
BANK_ESTABLISHED  = "2001"

ADMIN_NAME        = "Baloch Khan KB"
ADMIN_USERNAME    = "balochkhan"
ADMIN_PASSWORD    = "BOB@admin2006"
ADMIN_CNIC        = "5210293943391"

MIN_OPENING_BAL   = 10000
MIN_DEPOSIT       = 100
MIN_WITHDRAW      = 500
MAX_WITHDRAW_DAY  = 100000
MIN_TRANSFER      = 100000
MIN_LOAN          = 10000
MAX_LOAN          = 1000000
MIN_FD            = 5000

# ================================================================
#                     DATA STORAGE (Dictionaries Only)
# ================================================================

# Main accounts storage
accounts = {}

# Transactions per account
transactions = {}

# Loans per account
loans = {}

# Debit cards per account
cards = {}

# Fixed deposits per account
fixed_deposits = {}

# Beneficiaries per account
beneficiaries = {}

# Cheque books per account
cheque_books = {}

# Notifications per account
notifications = {}

# ================================================================
#                     UTILITY FUNCTIONS
# ================================================================

def clear_screen():
    """Clear terminal screen"""
    os.system("cls" if os.name == "nt" else "clear")

def get_datetime():
    """Return current date and time"""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_date():
    """Return current date"""
    return datetime.datetime.now().strftime("%Y-%m-%d")

def get_time():
    """Return current time"""
    return datetime.datetime.now().strftime("%H:%M:%S")

def slow_print(text, speed=0.03):
    """Print text letter by letter"""
    for letter in text:
        print(letter, end="", flush=True)
        time.sleep(speed)
    print()

def print_line(symbol="=", count=65):
    """Print a line of symbols"""
    print(symbol * count)

def print_header(title):
    """Print a formatted section header"""
    print_line()
    print(BOLD + CYAN + f"{title:^65}" + RESET)
    print_line()

def print_subheader(title):
    """Print a smaller section header"""
    print_line("-", 65)
    print(BOLD + f"  {title}" + RESET)
    print_line("-", 65)

def print_success(msg):
    """Green success message"""
    print(f"\n{GREEN}{BOLD}  ✔  {msg}{RESET}\n")

def print_error(msg):
    """Red error message"""
    print(f"\n{RED}{BOLD}  ✘  {msg}{RESET}\n")

def print_warning(msg):
    """Yellow warning message"""
    print(f"\n{YELLOW}{BOLD}  ⚠  {msg}{RESET}\n")

def print_info(msg):
    """Blue info message"""
    print(f"\n{BLUE}{BOLD}  ℹ  {msg}{RESET}\n")

def wait_enter():
    """Wait for user to press Enter"""
    input(f"\n{YELLOW}  Press ENTER to continue...{RESET}")

def loading(message="Processing", seconds=1.5):
    """Show loading animation"""
    print(f"\n{CYAN}  {message}", end="")
    count = int(seconds / 0.15)
    for i in range(count):
        print(".", end="", flush=True)
        time.sleep(0.15)
    print(f"  Done!{RESET}")
    time.sleep(0.3)

def generate_account_number():
    """Generate a unique 10-digit account number"""
    while True:
        first   = str(random.randint(1, 9))
        rest    = ""
        counter = 0
        while counter < 9:
            rest    = rest + str(random.randint(0, 9))
            counter = counter + 1
        acc_num = first + rest
        if acc_num not in accounts:
            return acc_num

def generate_txn_id():
    """Generate a unique transaction ID"""
    prefix = "TXN"
    number = str(random.randint(1000000, 9999999))
    return prefix + number

def generate_loan_id():
    """Generate a unique loan ID"""
    prefix = "LN"
    number = str(random.randint(100000, 999999))
    return prefix + number

def generate_card_number():
    """Generate a 16-digit card number in groups of 4"""
    part1 = str(random.randint(4000, 4999))
    part2 = str(random.randint(1000, 9999))
    part3 = str(random.randint(1000, 9999))
    part4 = str(random.randint(1000, 9999))
    return part1 + "-" + part2 + "-" + part3 + "-" + part4

def generate_cvv():
    """Generate 3-digit CVV"""
    return str(random.randint(100, 999))

def generate_fd_id():
    """Generate fixed deposit ID"""
    prefix = "FD"
    number = str(random.randint(100000, 999999))
    return prefix + number

def generate_cheque_id():
    """Generate cheque book ID"""
    prefix = "CHQ"
    number = str(random.randint(10000, 99999))
    return prefix + number

def mask_account(acc_num):
    """Mask account number for display"""
    return "XXXXXX" + acc_num[-4:]

def mask_card_number(card_num):
    """Mask card number"""
    parts = card_num.split("-")
    return "XXXX-XXXX-XXXX-" + parts[3]

def is_valid_name(name):
    """Check if name is valid"""
    if len(name.strip()) < 2:
        return False
    for ch in name:
        if ch.isalpha() or ch == " ":
            pass
        else:
            return False
    return True

def is_valid_phone(phone):
    """Check if phone is valid"""
    if len(phone) != 11:
        return False
    for ch in phone:
        if ch.isdigit():
            pass
        else:
            return False
    return True

def is_valid_cnic(cnic):
    """Check if CNIC is valid"""
    if len(cnic) != 13:
        return False
    for ch in cnic:
        if ch.isdigit():
            pass
        else:
            return False
    return True

def is_valid_pin(pin):
    """Check if PIN is valid 4-digit number"""
    if len(pin) != 4:
        return False
    for ch in pin:
        if ch.isdigit():
            pass
        else:
            return False
    return True

def is_valid_amount(text):
    """Check if amount input is a valid positive number"""
    try:
        val = float(text)
        if val > 0:
            return True
        return False
    except:
        return False

def is_valid_email(email):
    """Check if email is valid"""
    if "@" in email and "." in email and len(email) > 6:
        return True
    return False

def is_valid_date(date_str):
    """Check if date format is DD-MM-YYYY"""
    try:
        datetime.datetime.strptime(date_str, "%d-%m-%Y")
        return True
    except:
        return False

def cnic_exists(cnic_input):
    """Check if CNIC is already registered"""
    for acc_num in accounts:
        if accounts[acc_num]["cnic"] == cnic_input:
            return True
    return False

def add_notification(acc_num, message):
    """Add a notification to account"""
    if acc_num not in notifications:
        notifications[acc_num] = {}
    notif_id = "N" + str(random.randint(10000, 99999))
    notifications[acc_num][notif_id] = {
        "message" : message,
        "date"    : get_datetime(),
        "read"    : False
    }

def record_transaction(acc_num, txn_type, amount, balance_after, description):
    """Record a transaction for an account"""
    if acc_num not in transactions:
        transactions[acc_num] = {}
    txn_id = generate_txn_id()
    transactions[acc_num][txn_id] = {
        "txn_id"     : txn_id,
        "type"       : txn_type,
        "amount"     : amount,
        "balance"    : balance_after,
        "description": description,
        "date"       : get_datetime()
    }
    return txn_id

def get_account_transaction_count(acc_num):
    """Get number of transactions for an account"""
    if acc_num not in transactions:
        return 0
    count = 0
    for txn_id in transactions[acc_num]:
        count = count + 1
    return count

def get_total_bank_balance():
    """Get total balance of all accounts"""
    total = 0.0
    for acc_num in accounts:
        total = total + accounts[acc_num]["balance"]
    return total

def get_total_active_loans():
    """Get total active loan amount"""
    total = 0.0
    for acc_num in loans:
        for loan_id in loans[acc_num]:
            if loans[acc_num][loan_id]["status"] == "Active":
                total = total + loans[acc_num][loan_id]["amount"]
    return total

def count_all_transactions():
    """Count all transactions across all accounts"""
    total = 0
    for acc_num in transactions:
        for txn_id in transactions[acc_num]:
            total = total + 1
    return total

def count_active_accounts():
    """Count accounts with Active status"""
    count = 0
    for acc_num in accounts:
        if accounts[acc_num]["status"] == "Active":
            count = count + 1
    return count

def count_blocked_accounts():
    """Count accounts with Blocked status"""
    count = 0
    for acc_num in accounts:
        if accounts[acc_num]["status"] == "Blocked":
            count = count + 1
    return count

def count_all_loans():
    """Count all loans"""
    count = 0
    for acc_num in loans:
        for loan_id in loans[acc_num]:
            count = count + 1
    return count

def count_active_loans():
    """Count all active loans"""
    count = 0
    for acc_num in loans:
        for loan_id in loans[acc_num]:
            if loans[acc_num][loan_id]["status"] == "Active":
                count = count + 1
    return count

def count_all_cards():
    """Count all issued cards"""
    count = 0
    for acc_num in cards:
        count = count + 1
    return count

def count_all_fds():
    """Count all fixed deposits"""
    count = 0
    for acc_num in fixed_deposits:
        for fd_id in fixed_deposits[acc_num]:
            count = count + 1
    return count

# ================================================================
#                     WELCOME SCREEN
# ================================================================

def show_welcome_screen():
    """Display the bank welcome screen"""
    clear_screen()
    print(BOLD + CYAN)
    print_line("=", 65)
    print()
    print("       ██████╗  ██████╗ ██████╗ ")
    print("       ██╔══██╗██╔═══██╗██╔══██╗")
    print("       ██████╔╝██║   ██║██████╔╝")
    print("       ██╔══██╗██║   ██║██╔══██╗")
    print("       ██████╔╝╚██████╔╝██████╔╝")
    print("       ╚═════╝  ╚═════╝ ╚═════╝ ")
    print()
    print(f"{'BANK OF BALOCHISTAN':^65}")
    print(f"{'Serving Balochistan with Pride':^65}")
    print(f"{'Established: 2026  |  Quetta, Balochistan':^65}")
    print()
    print_line("=", 65)
    print(RESET)

    slow_print(f"  Welcome to {BANK_NAME}!", 0.04)
    print(f"\n  {CYAN}Date & Time : {get_datetime()}{RESET}")
    print(f"  {CYAN}Location    : {BANK_ADDRESS}{RESET}")
    print(f"  {CYAN}Hotline     : {BANK_PHONE}{RESET}")
    print()
    wait_enter()

# ================================================================
#                     MAIN MENU
# ================================================================

def show_main_menu():
    """Show the main menu and return choice"""
    clear_screen()
    print_header(f"  {BANK_NAME}  ")
    print()
    print(f"  {CYAN}{get_datetime()}{RESET}")
    print()
    print_line("-", 65)
    print(f"  {BOLD}MAIN MENU{RESET}")
    print_line("-", 65)
    print()
    print(f"  {GREEN}  1.{RESET}  Customer Login")
    print(f"  {GREEN}  2.{RESET}  Open New Account")
    print(f"  {GREEN}  3.{RESET}  Admin Login  (Baloch Khan KB)")
    print(f"  {YELLOW}  4.{RESET}  About Bank of Balochistan")
    print(f"  {RED}  5.{RESET}  Exit")
    print()
    print_line("=", 65)
    choice = input(f"\n{YELLOW}  Enter choice (1-5): {RESET}").strip()
    return choice

# ================================================================
#                     ABOUT BANK
# ================================================================

def show_about_bank():
    """Display bank information"""
    clear_screen()
    print_header("ABOUT BANK OF BALOCHISTAN")
    print()
    print(f"  {BOLD}Bank Name    :{RESET}  {BANK_NAME}")
    print(f"  {BOLD}Short Name   :{RESET}  {BANK_SHORT}")
    print(f"  {BOLD}Slogan       :{RESET}  {BANK_SLOGAN}")
    print(f"  {BOLD}Established  :{RESET}  {BANK_ESTABLISHED}")
    print(f"  {BOLD}Address      :{RESET}  {BANK_ADDRESS}")
    print(f"  {BOLD}Phone        :{RESET}  {BANK_PHONE}")
    print(f"  {BOLD}Email        :{RESET}  {BANK_EMAIL}")
    print()
    print_line("-", 65)
    print(f"  {BOLD}Services Offered:{RESET}")
    print_line("-", 65)
    print()
    print("   ✔  Savings Account")
    print("   ✔  Current Account")
    print("   ✔  Salary Account")
    print("   ✔  Student Account")
    print("   ✔  Business Account")
    print("   ✔  Cash Deposits & Withdrawals")
    print("   ✔  Online Fund Transfer")
    print("   ✔  Personal, Home, Car, Education Loans")
    print("   ✔  Debit Card Services")
    print("   ✔  Fixed Deposit Schemes")
    print("   ✔  Cheque Book Services")
    print("   ✔  24/7 Customer Support")
    print()
    print_line("-", 65)
    print(f"  {BOLD}Admin / Manager:{RESET}  {ADMIN_NAME}")
    print_line("=", 65)
    wait_enter()

# ================================================================
#                     OPEN NEW ACCOUNT
# ================================================================

def open_new_account():
    """Create a new bank account"""
    clear_screen()
    print_header("OPEN NEW ACCOUNT - BANK OF BALOCHISTAN")
    print()
    print(f"  {CYAN}Please fill in your personal details carefully.{RESET}")
    print(f"  {YELLOW}All fields are required unless stated optional.{RESET}")
    print()

    # --- Full Name ---
    full_name = ""
    while True:
        full_name = input("  Full Name                  : ").strip().title()
        if is_valid_name(full_name):
            break
        print_error("Invalid name. Use letters and spaces only. Minimum 2 characters.")

    # --- Father's Name ---
    father_name = ""
    while True:
        father_name = input("  Father's Name              : ").strip().title()
        if is_valid_name(father_name):
            break
        print_error("Invalid name. Use letters and spaces only.")

    # --- Mother's Name ---
    mother_name = ""
    while True:
        mother_name = input("  Mother's Name              : ").strip().title()
        if is_valid_name(mother_name):
            break
        print_error("Invalid name.")

    # --- Date of Birth ---
    date_of_birth = ""
    while True:
        date_of_birth = input("  Date of Birth (DD-MM-YYYY) : ").strip()
        if is_valid_date(date_of_birth):
            break
        print_error("Invalid date. Use format DD-MM-YYYY (example: 15-03-1995).")

    # --- Gender ---
    gender = ""
    while True:
        gender = input("  Gender (M/F/O)             : ").strip().upper()
        if gender == "M" or gender == "F" or gender == "O":
            break
        print_error("Enter M for Male, F for Female, O for Other.")

    # --- CNIC ---
    cnic = ""
    while True:
        cnic = input("  CNIC (13 digits, no dashes): ").strip()
        if not is_valid_cnic(cnic):
            print_error("CNIC must be exactly 13 digits. Example: 5410012345678")
        elif cnic_exists(cnic):
            print_error("This CNIC is already registered in our system.")
        else:
            break

    # --- Phone ---
    phone = ""
    while True:
        phone = input("  Phone Number (11 digits)   : ").strip()
        if is_valid_phone(phone):
            break
        print_error("Phone must be exactly 11 digits. Example: 03001234567")

    # --- Alternate Phone ---
    alt_phone = input("  Alternate Phone (optional) : ").strip()
    if alt_phone == "":
        alt_phone = "Not Provided"

    # --- Email ---
    email = ""
    while True:
        email = input("  Email Address              : ").strip().lower()
        if is_valid_email(email):
            break
        print_error("Invalid email. Example: name@example.com")

    # --- Address ---
    address = input("  Home Address               : ").strip()
    if address == "":
        address = "Not Provided"

    # --- City ---
    city = input("  City                       : ").strip().title()
    if city == "":
        city = "Quetta"

    # --- Occupation ---
    occupation = input("  Occupation                 : ").strip().title()
    if occupation == "":
        occupation = "Not Specified"

    # --- Account Type ---
    print()
    print(f"  {BOLD}Account Types Available:{RESET}")
    print()
    print("    1.  Savings Account  (Interest: 5% per year)")
    print("    2.  Current Account  (No interest)")
    print("    3.  Salary Account   (Interest: 3% per year)")
    print("    4.  Student Account  (Interest: 4% per year)")
    print("    5.  Business Account (Interest: 2% per year)")
    print()

    account_type = ""
    while True:
        acc_choice = input("  Choose Account Type (1-5)  : ").strip()
        if acc_choice == "1":
            account_type = "Savings"
            break
        elif acc_choice == "2":
            account_type = "Current"
            break
        elif acc_choice == "3":
            account_type = "Salary"
            break
        elif acc_choice == "4":
            account_type = "Student"
            break
        elif acc_choice == "5":
            account_type = "Business"
            break
        else:
            print_error("Please choose a number between 1 and 5.")

    # --- Currency ---
    print()
    print(f"  {BOLD}Account Currency:{RESET}")
    print()
    print("    1.  PKR  (Pakistani Rupee)")
    print("    2.  USD  (US Dollar)")
    print("    3.  SAR  (Saudi Riyal)")
    print()

    currency = ""
    while True:
        cur_choice = input("  Choose Currency (1-3)      : ").strip()
        if cur_choice == "1":
            currency = "PKR"
            break
        elif cur_choice == "2":
            currency = "USD"
            break
        elif cur_choice == "3":
            currency = "SAR"
            break
        else:
            print_error("Please choose 1, 2, or 3.")

    # --- Opening Balance ---
    opening_balance = 0.0
    while True:
        bal_input = input(f"\n  Opening Balance (min {currency} {MIN_OPENING_BAL:,}): ").strip()
        if is_valid_amount(bal_input):
            opening_balance = float(bal_input)
            if opening_balance >= MIN_OPENING_BAL:
                break
            else:
                print_error(f"Minimum opening balance is {currency} {MIN_OPENING_BAL:,}.")
        else:
            print_error("Invalid amount. Enter a positive number.")

    # --- PIN Setup ---
    print()
    print(f"  {BOLD}Set Your 4-Digit PIN:{RESET}")
    print(f"  {YELLOW}  Your PIN is used for transactions. Keep it secret!{RESET}")
    print()

    pin = ""
    while True:
        pin = input("  Enter 4-digit PIN          : ").strip()
        if not is_valid_pin(pin):
            print_error("PIN must be exactly 4 digits (numbers only).")
            continue
        confirm_pin = input("  Confirm PIN                : ").strip()
        if pin == confirm_pin:
            break
        else:
            print_error("PINs do not match. Please try again.")

    # --- Generate Account Number ---
    acc_num = generate_account_number()

    # --- Save Account ---
    accounts[acc_num] = {
        "account_number" : acc_num,
        "full_name"      : full_name,
        "father_name"    : father_name,
        "mother_name"    : mother_name,
        "date_of_birth"  : date_of_birth,
        "gender"         : gender,
        "cnic"           : cnic,
        "phone"          : phone,
        "alt_phone"      : alt_phone,
        "email"          : email,
        "address"        : address,
        "city"           : city,
        "occupation"     : occupation,
        "account_type"   : account_type,
        "currency"       : currency,
        "balance"        : opening_balance,
        "pin"            : pin,
        "status"         : "Active",
        "created_date"   : get_date(),
        "created_time"   : get_time(),
        "wrong_attempts" : 0,
        "last_login"     : "Never"
    }

    # Initialize data structures for account
    transactions[acc_num]    = {}
    beneficiaries[acc_num]   = {}
    notifications[acc_num]   = {}

    # Record opening transaction
    txn_id = record_transaction(
        acc_num,
        "Account Opening",
        opening_balance,
        opening_balance,
        "Initial deposit on account opening"
    )

    # Add welcome notification
    add_notification(acc_num, f"Welcome to {BANK_NAME}! Your account has been opened successfully.")

    loading("Creating your account")

    # --- Show Account Details ---
    clear_screen()
    print_header("ACCOUNT OPENED SUCCESSFULLY!")
    print()
    print(f"{GREEN}{BOLD}  Congratulations! Your account has been created.{RESET}")
    print()
    print_line("-", 65)
    print(f"  {BOLD}Account Holder   :{RESET}  {full_name}")
    print(f"  {BOLD}Account Number   :{RESET}  {CYAN}{BOLD}{acc_num}{RESET}")
    print(f"  {BOLD}Account Type     :{RESET}  {account_type}")
    print(f"  {BOLD}Currency         :{RESET}  {currency}")
    print(f"  {BOLD}Opening Balance  :{RESET}  {GREEN}{currency} {opening_balance:,.2f}{RESET}")
    print(f"  {BOLD}Account Status   :{RESET}  {GREEN}Active{RESET}")
    print(f"  {BOLD}Date Opened      :{RESET}  {get_date()}")
    print(f"  {BOLD}Transaction ID   :{RESET}  {txn_id}")
    print_line("-", 65)
    print()
    print(f"  {YELLOW}⚠  IMPORTANT: Save your Account Number and PIN!{RESET}")
    print(f"  {YELLOW}⚠  Never share your PIN with anyone!{RESET}")
    print(f"  {YELLOW}⚠  Bank of Balochistan never asks for your PIN.{RESET}")
    print()
    print_line("=", 65)
    wait_enter()

# ================================================================
#                     CUSTOMER LOGIN
# ================================================================

def customer_login():
    """Handle customer login and return account number"""
    clear_screen()
    print_header("CUSTOMER LOGIN - BANK OF BALOCHISTAN")
    print()

    entered_acc = input("  Enter Account Number : ").strip()

    if entered_acc not in accounts:
        print_error("Account not found! Please check your account number.")
        wait_enter()
        return None

    acc = accounts[entered_acc]

    # Check account status
    if acc["status"] == "Blocked":
        print_error("Your account is BLOCKED due to multiple wrong PIN attempts.")
        print_info("Please visit your nearest branch or contact Admin to unblock.")
        print(f"  Helpline : {BANK_PHONE}")
        wait_enter()
        return None

    if acc["status"] == "Frozen":
        print_error("Your account is FROZEN. Please contact Bank of Balochistan.")
        print(f"  Phone : {BANK_PHONE}")
        wait_enter()
        return None

    if acc["status"] == "Closed":
        print_error("This account has been CLOSED.")
        wait_enter()
        return None

    # PIN verification — 3 attempts
    max_attempts = 3
    attempt      = 0

    while attempt < max_attempts:
        pin_input = input("  Enter 4-digit PIN    : ").strip()

        if pin_input == acc["pin"]:
            acc["wrong_attempts"] = 0
            acc["last_login"]     = get_datetime()
            loading("Logging in")
            print_success(f"Login successful! Welcome, {acc['full_name']}!")
            time.sleep(1)
            return entered_acc
        else:
            attempt                = attempt + 1
            remaining              = max_attempts - attempt
            acc["wrong_attempts"]  = acc["wrong_attempts"] + 1

            if remaining > 0:
                print_error(f"Wrong PIN! You have {remaining} attempt(s) remaining.")
            else:
                acc["status"] = "Blocked"
                print_error("Too many wrong PIN attempts! Your account has been BLOCKED.")
                print_info("Contact Baloch Khan KB (Admin) or visit branch to unblock.")
                wait_enter()
                return None

    wait_enter()
    return None

# ================================================================
#                     CUSTOMER DASHBOARD
# ================================================================

def customer_dashboard(acc_num):
    """Main dashboard for logged-in customer"""
    while True:
        acc = accounts[acc_num]
        clear_screen()

        # Count unread notifications
        unread_count = 0
        if acc_num in notifications:
            for notif_id in notifications[acc_num]:
                if notifications[acc_num][notif_id]["read"] == False:
                    unread_count = unread_count + 1

        print_header(f"WELCOME, {acc['full_name'].upper()}")
        print()
        print(f"  {BOLD}Account No   :{RESET}  {CYAN}{acc_num}{RESET}")
        print(f"  {BOLD}Account Type :{RESET}  {acc['account_type']}")
        print(f"  {BOLD}Balance      :{RESET}  {GREEN}{BOLD}{acc['currency']} {acc['balance']:,.2f}{RESET}")
        print(f"  {BOLD}Status       :{RESET}  {GREEN}{acc['status']}{RESET}")
        print(f"  {BOLD}Last Login   :{RESET}  {acc['last_login']}")
        if unread_count > 0:
            print(f"  {YELLOW}{BOLD}Notifications: {unread_count} unread message(s){RESET}")
        print()
        print_line("-", 65)
        print(f"  {BOLD}BANKING SERVICES{RESET}")
        print_line("-", 65)
        print()
        print(f"  {GREEN}  1.{RESET}  Deposit Money")
        print(f"  {GREEN}  2.{RESET}  Withdraw Money")
        print(f"  {GREEN}  3.{RESET}  Transfer Money")
        print(f"  {GREEN}  4.{RESET}  Check Balance")
        print(f"  {GREEN}  5.{RESET}  Mini Statement  (Last 5)")
        print(f"  {GREEN}  6.{RESET}  Full Statement")
        print(f"  {GREEN}  7.{RESET}  My Profile")
        print(f"  {GREEN}  8.{RESET}  Update Profile")
        print(f"  {GREEN}  9.{RESET}  Change PIN")
        print(f"  {GREEN} 10.{RESET}  Debit Card Services")
        print(f"  {GREEN} 11.{RESET}  Apply for Loan")
        print(f"  {GREEN} 12.{RESET}  My Loans & Repayments")
        print(f"  {GREEN} 13.{RESET}  Fixed Deposit Scheme")
        print(f"  {GREEN} 14.{RESET}  My Fixed Deposits")
        print(f"  {GREEN} 15.{RESET}  Manage Beneficiaries")
        print(f"  {GREEN} 16.{RESET}  Cheque Book Services")
        print(f"  {GREEN} 17.{RESET}  Notifications")
        print(f"  {GREEN} 18.{RESET}  Interest Calculator")
        print(f"  {GREEN} 19.{RESET}  Currency Converter")
        print(f"  {GREEN} 20.{RESET}  EMI Calculator")
        print(f"  {RED}  21.{RESET}  Logout")
        print()
        print_line("=", 65)

        choice = input(f"\n{YELLOW}  Enter choice (1-21): {RESET}").strip()

        if   choice == "1":  deposit_money(acc_num)
        elif choice == "2":  withdraw_money(acc_num)
        elif choice == "3":  transfer_money(acc_num)
        elif choice == "4":  check_balance(acc_num)
        elif choice == "5":  mini_statement(acc_num)
        elif choice == "6":  full_statement(acc_num)
        elif choice == "7":  my_profile(acc_num)
        elif choice == "8":  update_profile(acc_num)
        elif choice == "9":  change_pin(acc_num)
        elif choice == "10": debit_card_menu(acc_num)
        elif choice == "11": apply_loan(acc_num)
        elif choice == "12": my_loans_menu(acc_num)
        elif choice == "13": apply_fixed_deposit(acc_num)
        elif choice == "14": my_fixed_deposits(acc_num)
        elif choice == "15": manage_beneficiaries(acc_num)
        elif choice == "16": cheque_book_menu(acc_num)
        elif choice == "17": view_notifications(acc_num)
        elif choice == "18": interest_calculator()
        elif choice == "19": currency_converter()
        elif choice == "20": emi_calculator()
        elif choice == "21":
            print_success(f"You have been logged out. Thank you, {acc['full_name']}!")
            time.sleep(1.5)
            break
        else:
            print_error("Invalid choice! Please enter a number from 1 to 21.")
            wait_enter()

# ================================================================
#                     DEPOSIT MONEY
# ================================================================

def deposit_money(acc_num):
    """Deposit money into account"""
    clear_screen()
    print_header("DEPOSIT MONEY")
    acc = accounts[acc_num]
    print()
    print(f"  Account      : {mask_account(acc_num)}")
    print(f"  Account Name : {acc['full_name']}")
    print(f"  Balance      : {GREEN}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print()
    print_line("-", 65)

    amount = 0.0
    while True:
        amt_input = input(f"\n  Enter deposit amount ({acc['currency']}) : ").strip()
        if is_valid_amount(amt_input):
            amount = float(amt_input)
            if amount < MIN_DEPOSIT:
                print_error(f"Minimum deposit is {acc['currency']} {MIN_DEPOSIT:,}.")
            elif amount > 5000000:
                print_error("Maximum single deposit is 50,00,000.")
            else:
                break
        else:
            print_error("Invalid amount. Please enter a positive number.")

    description = input("  Description (optional)         : ").strip()
    if description == "":
        description = "Cash Deposit"

    # Confirm deposit
    print()
    print_line("-", 65)
    print(f"  {BOLD}Deposit Confirmation:{RESET}")
    print_line("-", 65)
    print(f"  Account      : {mask_account(acc_num)}")
    print(f"  Amount       : {GREEN}{acc['currency']} {amount:,.2f}{RESET}")
    print(f"  Description  : {description}")
    print_line("-", 65)

    confirm = input("\n  Confirm deposit? (yes/no) : ").strip().lower()
    if confirm != "yes":
        print_warning("Deposit cancelled.")
        wait_enter()
        return

    loading("Processing your deposit")

    acc["balance"] = acc["balance"] + amount

    txn_id = record_transaction(
        acc_num,
        "Deposit",
        amount,
        acc["balance"],
        description
    )

    add_notification(acc_num, f"Deposit of {acc['currency']} {amount:,.2f} credited. Balance: {acc['currency']} {acc['balance']:,.2f}")

    clear_screen()
    print_header("DEPOSIT SUCCESSFUL")
    print()
    print(f"  {GREEN}{BOLD}✔  Your deposit was processed successfully!{RESET}")
    print()
    print_line("-", 65)
    print(f"  Transaction ID  : {CYAN}{txn_id}{RESET}")
    print(f"  Deposit Amount  : {GREEN}{acc['currency']} {amount:,.2f}{RESET}")
    print(f"  New Balance     : {GREEN}{BOLD}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print(f"  Description     : {description}")
    print(f"  Date & Time     : {get_datetime()}")
    print_line("-", 65)
    wait_enter()

# ================================================================
#                     WITHDRAW MONEY
# ================================================================

def withdraw_money(acc_num):
    """Withdraw money from account"""
    clear_screen()
    print_header("WITHDRAW MONEY")
    acc = accounts[acc_num]
    print()
    print(f"  Account      : {mask_account(acc_num)}")
    print(f"  Account Name : {acc['full_name']}")
    print(f"  Balance      : {GREEN}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print(f"  Daily Limit  : {acc['currency']} {MAX_WITHDRAW_DAY:,.2f}")
    print()
    print_line("-", 65)

    amount = 0.0
    while True:
        amt_input = input(f"\n  Enter withdrawal amount ({acc['currency']}) : ").strip()
        if is_valid_amount(amt_input):
            amount = float(amt_input)
            if amount < MIN_WITHDRAW:
                print_error(f"Minimum withdrawal is {acc['currency']} {MIN_WITHDRAW:,}.")
            elif amount > MAX_WITHDRAW_DAY:
                print_error(f"Daily withdrawal limit is {acc['currency']} {MAX_WITHDRAW_DAY:,}.")
            elif amount > acc["balance"]:
                print_error("Insufficient balance!")
                print(f"  Available : {acc['currency']} {acc['balance']:,.2f}")
            else:
                break
        else:
            print_error("Invalid amount.")

    # PIN verification
    pin_input = input("\n  Enter your PIN to confirm : ").strip()
    if pin_input != acc["pin"]:
        print_error("Wrong PIN! Withdrawal cancelled for security.")
        wait_enter()
        return

    # Confirm
    print()
    print_line("-", 65)
    print(f"  {BOLD}Withdrawal Confirmation:{RESET}")
    print_line("-", 65)
    print(f"  Account      : {mask_account(acc_num)}")
    print(f"  Amount       : {RED}{acc['currency']} {amount:,.2f}{RESET}")
    print(f"  Balance After: {GREEN}{acc['currency']} {acc['balance'] - amount:,.2f}{RESET}")
    print_line("-", 65)

    confirm = input("\n  Confirm withdrawal? (yes/no) : ").strip().lower()
    if confirm != "yes":
        print_warning("Withdrawal cancelled.")
        wait_enter()
        return

    loading("Processing withdrawal")

    acc["balance"] = acc["balance"] - amount

    txn_id = record_transaction(
        acc_num,
        "Withdrawal",
        amount,
        acc["balance"],
        "Cash Withdrawal"
    )

    add_notification(acc_num, f"Withdrawal of {acc['currency']} {amount:,.2f}. Balance: {acc['currency']} {acc['balance']:,.2f}")

    clear_screen()
    print_header("WITHDRAWAL SUCCESSFUL")
    print()
    print(f"  {GREEN}{BOLD}✔  Withdrawal processed successfully!{RESET}")
    print()
    print_line("-", 65)
    print(f"  Transaction ID   : {CYAN}{txn_id}{RESET}")
    print(f"  Amount Withdrawn : {RED}{acc['currency']} {amount:,.2f}{RESET}")
    print(f"  Remaining Balance: {GREEN}{BOLD}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print(f"  Date & Time      : {get_datetime()}")
    print_line("-", 65)
    wait_enter()

# ================================================================
#                     TRANSFER MONEY
# ================================================================

def transfer_money(acc_num):
    """Transfer money to another account"""
    clear_screen()
    print_header("TRANSFER MONEY")
    acc = accounts[acc_num]
    print()
    print(f"  Your Account : {mask_account(acc_num)}")
    print(f"  Balance      : {GREEN}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print()
    print_line("-", 65)
    print(f"  {BOLD}Transfer Options:{RESET}")
    print_line("-", 65)
    print()
    print("    1.  Transfer by Account Number")
    print("    2.  Transfer to Saved Beneficiary")
    print("    3.  Go Back")
    print()

    t_option = input("  Choose option (1-3) : ").strip()

    receiver_acc = ""

    if t_option == "1":
        while True:
            receiver_acc = input("\n  Enter receiver account number : ").strip()
            if receiver_acc == acc_num:
                print_error("You cannot transfer to your own account.")
            elif receiver_acc not in accounts:
                print_error("Receiver account not found!")
            elif accounts[receiver_acc]["status"] != "Active":
                print_error("Receiver account is not active. Cannot transfer.")
            else:
                break

    elif t_option == "2":
        bene = beneficiaries.get(acc_num, {})
        if len(bene) == 0:
            print_warning("No saved beneficiaries found. Please add one first.")
            wait_enter()
            return

        print()
        print_subheader("SAVED BENEFICIARIES")
        count = 0
        bene_list_keys = {}
        for bene_id in bene:
            count = count + 1
            bene_list_keys[str(count)] = bene_id
            print(f"    {count}.  {bene[bene_id]['nickname']}  —  {bene[bene_id]['name']}  ({mask_account(bene[bene_id]['acc_num'])})")

        print()
        while True:
            bene_choice = input("  Select beneficiary number : ").strip()
            if bene_choice in bene_list_keys:
                chosen_id    = bene_list_keys[bene_choice]
                receiver_acc = bene[chosen_id]["acc_num"]
                break
            else:
                print_error(f"Please enter a number between 1 and {count}.")

    elif t_option == "3":
        return
    else:
        print_error("Invalid option.")
        wait_enter()
        return

    recv_acc = accounts[receiver_acc]
    print()
    print(f"  {BOLD}Receiver Name    :{RESET}  {recv_acc['full_name']}")
    print(f"  {BOLD}Receiver Account :{RESET}  {mask_account(receiver_acc)}")
    print(f"  {BOLD}Receiver Bank    :{RESET}  {BANK_NAME}")
    print()

    amount = 0.0
    while True:
        amt_input = input(f"  Enter transfer amount ({acc['currency']}) : ").strip()
        if is_valid_amount(amt_input):
            amount = float(amt_input)
            if amount < MIN_TRANSFER:
                print_error(f"Minimum transfer is {acc['currency']} {MIN_TRANSFER:,}.")
            elif amount > acc["balance"]:
                print_error(f"Insufficient balance! Available: {acc['currency']} {acc['balance']:,.2f}")
            else:
                break
        else:
            print_error("Invalid amount.")

    remarks = input("  Remarks (optional)              : ").strip()
    if remarks == "":
        remarks = "Fund Transfer"

    pin_input = input("\n  Enter PIN to authorize          : ").strip()
    if pin_input != acc["pin"]:
        print_error("Wrong PIN! Transfer cancelled.")
        wait_enter()
        return

    print()
    print_line("-", 65)
    print(f"  {BOLD}Transfer Summary:{RESET}")
    print_line("-", 65)
    print(f"  From     : {acc['full_name']} ({mask_account(acc_num)})")
    print(f"  To       : {recv_acc['full_name']} ({mask_account(receiver_acc)})")
    print(f"  Amount   : {GREEN}{acc['currency']} {amount:,.2f}{RESET}")
    print(f"  Remarks  : {remarks}")
    print_line("-", 65)

    confirm = input("\n  Confirm transfer? (yes/no) : ").strip().lower()
    if confirm != "yes":
        print_warning("Transfer cancelled.")
        wait_enter()
        return

    loading("Transferring funds")

    acc["balance"]      = acc["balance"] - amount
    recv_acc["balance"] = recv_acc["balance"] + amount

    txn_id = record_transaction(
        acc_num,
        "Transfer Sent",
        amount,
        acc["balance"],
        f"To: {recv_acc['full_name']} | {remarks}"
    )

    record_transaction(
        receiver_acc,
        "Transfer Received",
        amount,
        recv_acc["balance"],
        f"From: {acc['full_name']} | {remarks}"
    )

    add_notification(acc_num,     f"Transfer of {acc['currency']} {amount:,.2f} sent to {recv_acc['full_name']}.")
    add_notification(receiver_acc, f"{acc['currency']} {amount:,.2f} received from {acc['full_name']}.")

    clear_screen()
    print_header("TRANSFER SUCCESSFUL")
    print()
    print(f"  {GREEN}{BOLD}✔  Money transferred successfully!{RESET}")
    print()
    print_line("-", 65)
    print(f"  Transaction ID  : {CYAN}{txn_id}{RESET}")
    print(f"  Transferred To  : {recv_acc['full_name']}")
    print(f"  Amount          : {GREEN}{acc['currency']} {amount:,.2f}{RESET}")
    print(f"  Your Balance    : {GREEN}{BOLD}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print(f"  Date & Time     : {get_datetime()}")
    print_line("-", 65)
    wait_enter()

# ================================================================
#                     CHECK BALANCE
# ================================================================

def check_balance(acc_num):
    """Display current balance"""
    clear_screen()
    print_header("ACCOUNT BALANCE ENQUIRY")
    acc = accounts[acc_num]
    print()
    print_line("-", 65)
    print(f"  {BOLD}Account Holder  :{RESET}  {acc['full_name']}")
    print(f"  {BOLD}Account Number  :{RESET}  {CYAN}{mask_account(acc_num)}{RESET}")
    print(f"  {BOLD}Account Type    :{RESET}  {acc['account_type']}")
    print(f"  {BOLD}Currency        :{RESET}  {acc['currency']}")
    print_line("-", 65)
    print()
    print(f"  {BOLD}Available Balance :{RESET}")
    print()
    print(f"     {GREEN}{BOLD}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print()
    print(f"  {BOLD}As of : {get_datetime()}{RESET}")
    print()
    print_line("-", 65)
    wait_enter()

# ================================================================
#                     MINI STATEMENT
# ================================================================

def mini_statement(acc_num):
    """Show last 5 transactions"""
    clear_screen()
    print_header("MINI STATEMENT — LAST 5 TRANSACTIONS")
    acc = accounts[acc_num]
    print()
    print(f"  Account  : {mask_account(acc_num)}")
    print(f"  Name     : {acc['full_name']}")
    print(f"  Balance  : {GREEN}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print()

    txn_dict = transactions.get(acc_num, {})

    if len(txn_dict) == 0:
        print_warning("No transactions found.")
        wait_enter()
        return

    # Get last 5 transactions
    # We build a list of txn values using a loop
    all_txns = {}
    count    = 0
    for txn_id in txn_dict:
        all_txns[count] = txn_dict[txn_id]
        count = count + 1

    # Print last 5
    start = count - 5
    if start < 0:
        start = 0

    print_line("-", 65)
    print(f"  {'Date & Time':<22}  {'Type':<18}  {'Amount':>12}  {'Balance':>12}")
    print_line("-", 65)

    index = start
    while index < count:
        txn = all_txns[index]
        t   = txn["type"]
        amt = txn["amount"]
        bal = txn["balance"]
        dt  = txn["date"]

        if t == "Deposit" or t == "Transfer Received" or t == "Account Opening" or t == "Loan Disbursed":
            color = GREEN
        else:
            color = RED

        print(f"  {dt:<22}  {t:<18}  {color}{acc['currency']}{amt:>9,.2f}{RESET}  {acc['currency']}{bal:>9,.2f}")
        index = index + 1

    print_line("-", 65)
    wait_enter()

# ================================================================
#                     FULL STATEMENT
# ================================================================

def full_statement(acc_num):
    """Show complete transaction history"""
    clear_screen()
    print_header("FULL ACCOUNT STATEMENT")
    acc = accounts[acc_num]
    print()
    print(f"  {BOLD}Account Holder  :{RESET}  {acc['full_name']}")
    print(f"  {BOLD}Account Number  :{RESET}  {CYAN}{acc_num}{RESET}")
    print(f"  {BOLD}Account Type    :{RESET}  {acc['account_type']}")
    print(f"  {BOLD}Current Balance :{RESET}  {GREEN}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print(f"  {BOLD}Statement Date  :{RESET}  {get_date()}")
    print()

    txn_dict = transactions.get(acc_num, {})

    if len(txn_dict) == 0:
        print_warning("No transactions found.")
        wait_enter()
        return

    total_credit = 0.0
    total_debit  = 0.0

    print_line("-", 65)
    print(f"  {'TXN ID':<12}  {'Date':<22}  {'Type':<18}  {'Amount':>10}  {'Balance':>10}")
    print_line("-", 65)

    for txn_id in txn_dict:
        txn = txn_dict[txn_id]
        t   = txn["type"]
        amt = txn["amount"]
        bal = txn["balance"]
        dt  = txn["date"]
        tid = txn["txn_id"]

        if t == "Deposit" or t == "Transfer Received" or t == "Account Opening" or t == "Loan Disbursed":
            color         = GREEN
            total_credit  = total_credit + amt
        else:
            color        = RED
            total_debit  = total_debit + amt

        print(f"  {tid:<12}  {dt:<22}  {t:<18}  {color}{acc['currency']}{amt:>7,.2f}{RESET}  {acc['currency']}{bal:>7,.2f}")

    print_line("-", 65)
    print()
    print(f"  Total Credits   : {GREEN}{acc['currency']} {total_credit:,.2f}{RESET}")
    print(f"  Total Debits    : {RED}{acc['currency']} {total_debit:,.2f}{RESET}")
    print(f"  Net Balance     : {GREEN}{BOLD}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print_line("-", 65)
    wait_enter()

# ================================================================
#                     MY PROFILE
# ================================================================

def my_profile(acc_num):
    """Display full customer profile"""
    clear_screen()
    print_header("MY PROFILE")
    acc = accounts[acc_num]
    print()
    print_subheader("PERSONAL INFORMATION")
    print()
    print(f"  Full Name       :  {acc['full_name']}")
    print(f"  Father's Name   :  {acc['father_name']}")
    print(f"  Mother's Name   :  {acc['mother_name']}")
    print(f"  Date of Birth   :  {acc['date_of_birth']}")
    print(f"  Gender          :  {'Male' if acc['gender']=='M' else 'Female' if acc['gender']=='F' else 'Other'}")
    print(f"  CNIC            :  {acc['cnic'][:5]}-{acc['cnic'][5:12]}-{acc['cnic'][12]}")
    print(f"  Phone           :  {acc['phone']}")
    print(f"  Alt. Phone      :  {acc['alt_phone']}")
    print(f"  Email           :  {acc['email']}")
    print(f"  Address         :  {acc['address']}")
    print(f"  City            :  {acc['city']}")
    print(f"  Occupation      :  {acc['occupation']}")
    print()
    print_subheader("ACCOUNT INFORMATION")
    print()
    print(f"  Account Number  :  {CYAN}{acc_num}{RESET}")
    print(f"  Account Type    :  {acc['account_type']}")
    print(f"  Currency        :  {acc['currency']}")
    print(f"  Balance         :  {GREEN}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print(f"  Account Status  :  {GREEN}{acc['status']}{RESET}")
    print(f"  Date Opened     :  {acc['created_date']}")
    print(f"  Time Opened     :  {acc['created_time']}")
    print(f"  Last Login      :  {acc['last_login']}")
    print(f"  Total Txns      :  {get_account_transaction_count(acc_num)}")
    print()
    print_line("=", 65)
    wait_enter()

# ================================================================
#                     UPDATE PROFILE
# ================================================================

def update_profile(acc_num):
    """Update customer profile"""
    clear_screen()
    print_header("UPDATE PROFILE")
    acc = accounts[acc_num]
    print()
    print(f"  {CYAN}What would you like to update?{RESET}")
    print()
    print("    1.  Phone Number")
    print("    2.  Alternate Phone")
    print("    3.  Email Address")
    print("    4.  Home Address")
    print("    5.  City")
    print("    6.  Occupation")
    print("    7.  Back")
    print()

    choice = input("  Enter choice (1-7) : ").strip()

    if choice == "1":
        while True:
            new_phone = input("  New Phone Number (11 digits) : ").strip()
            if is_valid_phone(new_phone):
                acc["phone"] = new_phone
                print_success("Phone number updated successfully!")
                break
            else:
                print_error("Invalid phone number.")

    elif choice == "2":
        new_alt = input("  New Alternate Phone : ").strip()
        if new_alt == "":
            new_alt = "Not Provided"
        acc["alt_phone"] = new_alt
        print_success("Alternate phone updated!")

    elif choice == "3":
        while True:
            new_email = input("  New Email Address : ").strip().lower()
            if is_valid_email(new_email):
                acc["email"] = new_email
                print_success("Email updated successfully!")
                break
            else:
                print_error("Invalid email address.")

    elif choice == "4":
        new_address = input("  New Home Address : ").strip()
        if new_address != "":
            acc["address"] = new_address
            print_success("Address updated successfully!")
        else:
            print_error("Address cannot be empty.")

    elif choice == "5":
        new_city = input("  New City : ").strip().title()
        if new_city != "":
            acc["city"] = new_city
            print_success("City updated successfully!")
        else:
            print_error("City cannot be empty.")

    elif choice == "6":
        new_occ = input("  New Occupation : ").strip().title()
        if new_occ != "":
            acc["occupation"] = new_occ
            print_success("Occupation updated successfully!")
        else:
            print_error("Occupation cannot be empty.")

    elif choice == "7":
        return
    else:
        print_error("Invalid choice.")

    wait_enter()

# ================================================================
#                     CHANGE PIN
# ================================================================

def change_pin(acc_num):
    """Change account PIN"""
    clear_screen()
    print_header("CHANGE PIN")
    acc = accounts[acc_num]
    print()

    old_pin = input("  Enter Current PIN   : ").strip()
    if old_pin != acc["pin"]:
        print_error("Wrong current PIN! Operation cancelled.")
        wait_enter()
        return

    while True:
        new_pin = input("  Enter New 4-digit PIN   : ").strip()
        if not is_valid_pin(new_pin):
            print_error("PIN must be exactly 4 digits.")
            continue
        if new_pin == old_pin:
            print_error("New PIN cannot be same as old PIN.")
            continue
        confirm_new = input("  Confirm New PIN         : ").strip()
        if new_pin == confirm_new:
            break
        else:
            print_error("PINs do not match. Try again.")

    loading("Updating your PIN")
    acc["pin"] = new_pin
    add_notification(acc_num, "Your PIN has been changed successfully.")
    print_success("PIN changed successfully! Please remember your new PIN.")
    print_warning("Never share your PIN with anyone — not even bank staff.")
    wait_enter()

# ================================================================
#                     DEBIT CARD MENU
# ================================================================

def debit_card_menu(acc_num):
    """Debit card management"""
    while True:
        clear_screen()
        print_header("DEBIT CARD SERVICES")
        print()
        print("    1.  Apply for Debit Card")
        print("    2.  View My Card")
        print("    3.  Block Card")
        print("    4.  Unblock Card")
        print("    5.  Card Transactions Limit")
        print("    6.  Go Back")
        print()
        choice = input("  Enter choice (1-6) : ").strip()

        if   choice == "1": apply_debit_card(acc_num)
        elif choice == "2": view_debit_card(acc_num)
        elif choice == "3": block_debit_card(acc_num)
        elif choice == "4": unblock_debit_card(acc_num)
        elif choice == "5": card_transaction_info()
        elif choice == "6": break
        else:
            print_error("Invalid choice.")
            wait_enter()

def apply_debit_card(acc_num):
    """Issue a debit card"""
    clear_screen()
    print_header("APPLY FOR DEBIT CARD")
    acc = accounts[acc_num]

    if acc_num in cards:
        print_warning("You already have a debit card.")
        print(f"  Card    : {mask_card_number(cards[acc_num]['card_number'])}")
        print(f"  Status  : {cards[acc_num]['status']}")
        wait_enter()
        return

    print()
    print(f"  {BOLD}Card Types Available:{RESET}")
    print()
    print("    1.  Classic Debit Card   (Daily Limit: PKR 25,000)")
    print("    2.  Gold Debit Card      (Daily Limit: PKR 50,000)")
    print("    3.  Platinum Debit Card  (Daily Limit: PKR 1,00,000)")
    print()

    card_type  = ""
    daily_lim  = 0

    while True:
        c_choice = input("  Choose card type (1-3) : ").strip()
        if c_choice == "1":
            card_type = "Classic"
            daily_lim = 25000
            break
        elif c_choice == "2":
            card_type = "Gold"
            daily_lim = 50000
            break
        elif c_choice == "3":
            card_type = "Platinum"
            daily_lim = 100000
            break
        else:
            print_error("Please choose 1, 2, or 3.")

    pin_input = input("\n  Enter PIN to apply : ").strip()
    if pin_input != acc["pin"]:
        print_error("Wrong PIN! Application cancelled.")
        wait_enter()
        return

    loading("Issuing your debit card")

    card_number  = generate_card_number()
    cvv          = generate_cvv()
    expiry_date  = (datetime.datetime.now() + datetime.timedelta(days=365*5)).strftime("%m/%Y")

    cards[acc_num] = {
        "card_number" : card_number,
        "card_type"   : card_type,
        "cvv"         : cvv,
        "expiry"      : expiry_date,
        "daily_limit" : daily_lim,
        "status"      : "Active",
        "issued_date" : get_date(),
        "holder_name" : acc["full_name"]
    }

    add_notification(acc_num, f"Your {card_type} Debit Card has been issued successfully.")

    clear_screen()
    print_header("DEBIT CARD ISSUED!")
    print()
    print(f"  {GREEN}{BOLD}✔  Your debit card is ready!{RESET}")
    print()
    print(f"  {CYAN}")
    print("  ┌──────────────────────────────────────────┐")
    print(f"  │  {BANK_NAME:<42}│")
    print("  │                                          │")
    print(f"  │  {card_number:<42}│")
    print("  │                                          │")
    print(f"  │  {acc['full_name'].upper()[:30]:<42}│")
    print(f"  │  Expiry: {expiry_date:<34}│")
    print(f"  │  {card_type} Card{' '*(37-len(card_type))}│")
    print("  └──────────────────────────────────────────┘")
    print(f"  {RESET}")
    print(f"  Daily Limit   : PKR {daily_lim:,.2f}")
    print(f"  Issued Date   : {get_date()}")
    print()
    print(f"  {YELLOW}⚠  Keep your card number and CVV safe!{RESET}")
    wait_enter()

def view_debit_card(acc_num):
    """View debit card details"""
    clear_screen()
    print_header("MY DEBIT CARD")
    acc = accounts[acc_num]

    if acc_num not in cards:
        print_warning("You do not have a debit card. Please apply first.")
        wait_enter()
        return

    card = cards[acc_num]
    print()
    print(f"  {CYAN}")
    print("  ┌──────────────────────────────────────────┐")
    print(f"  │  {BANK_NAME:<42}│")
    print("  │                                          │")
    print(f"  │  {card['card_number']:<42}│")
    print("  │                                          │")
    print(f"  │  {card['holder_name'].upper()[:30]:<42}│")
    print(f"  │  Expiry: {card['expiry']:<34}│")
    print(f"  │  {card['card_type']} Debit Card{' '*(31-len(card['card_type']))}│")
    print("  └──────────────────────────────────────────┘")
    print(f"  {RESET}")
    print(f"  Status      : {GREEN if card['status']=='Active' else RED}{BOLD}{card['status']}{RESET}")
    print(f"  Daily Limit : PKR {card['daily_limit']:,.2f}")
    print(f"  Issued Date : {card['issued_date']}")
    wait_enter()

def block_debit_card(acc_num):
    """Block debit card"""
    clear_screen()
    print_header("BLOCK DEBIT CARD")

    if acc_num not in cards:
        print_warning("No debit card found.")
        wait_enter()
        return

    if cards[acc_num]["status"] == "Blocked":
        print_warning("Your card is already blocked.")
        wait_enter()
        return

    print(f"\n  Card : {mask_card_number(cards[acc_num]['card_number'])}")
    confirm = input("\n  Block this card? (yes/no) : ").strip().lower()
    if confirm == "yes":
        cards[acc_num]["status"] = "Blocked"
        add_notification(acc_num, "Your debit card has been blocked.")
        print_success("Card blocked successfully.")
    else:
        print_warning("Operation cancelled.")
    wait_enter()

def unblock_debit_card(acc_num):
    """Unblock debit card"""
    clear_screen()
    print_header("UNBLOCK DEBIT CARD")

    if acc_num not in cards:
        print_warning("No debit card found.")
        wait_enter()
        return

    if cards[acc_num]["status"] == "Active":
        print_warning("Your card is already active.")
        wait_enter()
        return

    pin_input = input("\n  Enter PIN to unblock card : ").strip()
    if pin_input != accounts[acc_num]["pin"]:
        print_error("Wrong PIN!")
        wait_enter()
        return

    cards[acc_num]["status"] = "Active"
    add_notification(acc_num, "Your debit card has been unblocked.")
    print_success("Card unblocked successfully.")
    wait_enter()

def card_transaction_info():
    """Show card transaction limits"""
    clear_screen()
    print_header("CARD TRANSACTION LIMITS")
    print()
    print_line("-", 65)
    print(f"  {'Card Type':<15}  {'Daily Limit':>14}  {'Per Txn Limit':>14}")
    print_line("-", 65)
    print(f"  {'Classic':<15}  {'PKR 25,000':>14}  {'PKR 10,000':>14}")
    print(f"  {'Gold':<15}  {'PKR 50,000':>14}  {'PKR 25,000':>14}")
    print(f"  {'Platinum':<15}  {'PKR 1,00,000':>14}  {'PKR 50,000':>14}")
    print_line("-", 65)
    wait_enter()

# ================================================================
#                     APPLY FOR LOAN
# ================================================================

def apply_loan(acc_num):
    """Loan application"""
    clear_screen()
    print_header("APPLY FOR LOAN — BANK OF BALOCHISTAN")
    acc = accounts[acc_num]
    print()
    print(f"  {BOLD}Loan Products Available:{RESET}")
    print()
    print("  ┌────┬──────────────────┬──────────────┬────────────┐")
    print("  │ No │  Loan Type       │  Interest    │  Max Term  │")
    print("  ├────┼──────────────────┼──────────────┼────────────┤")
    print("  │  1 │  Personal Loan   │  12% / year  │  60 months │")
    print("  │  2 │  Home Loan       │   8% / year  │ 240 months │")
    print("  │  3 │  Car Loan        │  10% / year  │  84 months │")
    print("  │  4 │  Education Loan  │   6% / year  │  60 months │")
    print("  │  5 │  Business Loan   │  14% / year  │  60 months │")
    print("  │  6 │  Agriculture Loan│   7% / year  │  48 months │")
    print("  └────┴──────────────────┴──────────────┴────────────┘")
    print()

    loan_type     = ""
    interest_rate = 0.0
    max_term      = 0

    while True:
        l_choice = input("  Choose loan type (1-6) : ").strip()
        if l_choice == "1":
            loan_type     = "Personal"
            interest_rate = 12.0
            max_term      = 60
            break
        elif l_choice == "2":
            loan_type     = "Home"
            interest_rate = 8.0
            max_term      = 240
            break
        elif l_choice == "3":
            loan_type     = "Car"
            interest_rate = 10.0
            max_term      = 84
            break
        elif l_choice == "4":
            loan_type     = "Education"
            interest_rate = 6.0
            max_term      = 60
            break
        elif l_choice == "5":
            loan_type     = "Business"
            interest_rate = 14.0
            max_term      = 60
            break
        elif l_choice == "6":
            loan_type     = "Agriculture"
            interest_rate = 7.0
            max_term      = 48
            break
        else:
            print_error("Choose a number between 1 and 6.")

    print()
    print(f"  {BOLD}Loan Type    : {loan_type}{RESET}")
    print(f"  {BOLD}Interest     : {interest_rate}% per year{RESET}")
    print(f"  {BOLD}Maximum Term : {max_term} months{RESET}")
    print()

    loan_amount = 0.0
    while True:
        amt_input = input(f"  Loan Amount (min PKR {MIN_LOAN:,}) : ").strip()
        if is_valid_amount(amt_input):
            loan_amount = float(amt_input)
            if loan_amount < MIN_LOAN:
                print_error(f"Minimum loan amount is PKR {MIN_LOAN:,}.")
            elif loan_amount > MAX_LOAN:
                print_error(f"Maximum loan amount is PKR {MAX_LOAN:,}.")
            else:
                break
        else:
            print_error("Invalid amount.")

    term_months = 0
    while True:
        try:
            term_input  = input(f"  Loan Term (6 to {max_term} months) : ").strip()
            term_months = int(term_input)
            if term_months < 6 or term_months > max_term:
                print_error(f"Term must be between 6 and {max_term} months.")
            else:
                break
        except:
            print_error("Enter a valid whole number.")

    # Monthly payment calculation
    monthly_rate    = interest_rate / 100.0 / 12.0
    monthly_payment = loan_amount * (monthly_rate * (1 + monthly_rate) ** term_months) / ((1 + monthly_rate) ** term_months - 1)
    total_payment   = monthly_payment * term_months
    total_interest  = total_payment - loan_amount
    first_due       = (datetime.datetime.now() + datetime.timedelta(days=30)).strftime("%Y-%m-%d")

    print()
    print_line("-", 65)
    print(f"  {BOLD}Loan Summary:{RESET}")
    print_line("-", 65)
    print(f"  Loan Type         :  {loan_type} Loan")
    print(f"  Loan Amount       :  PKR {loan_amount:,.2f}")
    print(f"  Interest Rate     :  {interest_rate}% per annum")
    print(f"  Loan Term         :  {term_months} months")
    print(f"  Monthly Payment   :  {GREEN}PKR {monthly_payment:,.2f}{RESET}")
    print(f"  Total Interest    :  {RED}PKR {total_interest:,.2f}{RESET}")
    print(f"  Total Payable     :  PKR {total_payment:,.2f}")
    print(f"  First Due Date    :  {first_due}")
    print_line("-", 65)

    pin_input = input("\n  Enter PIN to confirm application : ").strip()
    if pin_input != acc["pin"]:
        print_error("Wrong PIN! Application cancelled.")
        wait_enter()
        return

    confirm = input("  Confirm loan application? (yes/no) : ").strip().lower()
    if confirm != "yes":
        print_warning("Loan application cancelled.")
        wait_enter()
        return

    loading("Processing loan application")

    loan_id = generate_loan_id()
    acc["balance"] = acc["balance"] + loan_amount

    if acc_num not in loans:
        loans[acc_num] = {}

    loans[acc_num][loan_id] = {
        "loan_id"         : loan_id,
        "loan_type"       : loan_type,
        "amount"          : loan_amount,
        "interest_rate"   : interest_rate,
        "term_months"     : term_months,
        "monthly_payment" : monthly_payment,
        "total_payment"   : total_payment,
        "total_interest"  : total_interest,
        "remaining"       : total_payment,
        "paid_so_far"     : 0.0,
        "status"          : "Active",
        "applied_date"    : get_date(),
        "first_due"       : first_due
    }

    record_transaction(acc_num, "Loan Disbursed", loan_amount, acc["balance"],
                       f"{loan_type} Loan | ID: {loan_id}")
    add_notification(acc_num, f"Your {loan_type} Loan of PKR {loan_amount:,.2f} has been approved and credited.")

    clear_screen()
    print_header("LOAN APPROVED!")
    print()
    print(f"  {GREEN}{BOLD}✔  Congratulations! Your loan is approved!{RESET}")
    print()
    print_line("-", 65)
    print(f"  Loan ID           :  {CYAN}{loan_id}{RESET}")
    print(f"  Amount Credited   :  {GREEN}PKR {loan_amount:,.2f}{RESET}")
    print(f"  New Balance       :  {GREEN}{BOLD}PKR {acc['balance']:,.2f}{RESET}")
    print(f"  Monthly Payment   :  PKR {monthly_payment:,.2f}")
    print(f"  First Due Date    :  {first_due}")
    print_line("-", 65)
    wait_enter()

# ================================================================
#                     MY LOANS MENU
# ================================================================

def my_loans_menu(acc_num):
    """View and manage loans"""
    while True:
        clear_screen()
        print_header("MY LOANS & REPAYMENTS")
        print()
        print("    1.  View All My Loans")
        print("    2.  Make Loan Repayment")
        print("    3.  Loan Repayment Schedule")
        print("    4.  Go Back")
        print()

        choice = input("  Enter choice (1-4) : ").strip()

        if   choice == "1": view_my_loans(acc_num)
        elif choice == "2": repay_loan(acc_num)
        elif choice == "3": loan_schedule(acc_num)
        elif choice == "4": break
        else:
            print_error("Invalid choice.")
            wait_enter()

def view_my_loans(acc_num):
    """View all loans of an account"""
    clear_screen()
    print_header("MY LOANS")
    acc       = accounts[acc_num]
    loan_dict = loans.get(acc_num, {})

    if len(loan_dict) == 0:
        print_warning("You have no loans.")
        wait_enter()
        return

    loan_count = 0
    for loan_id in loan_dict:
        loan_count = loan_count + 1
        loan       = loan_dict[loan_id]
        print()
        print(f"  {BOLD}Loan #{loan_count}{RESET}")
        print_line("-", 65)
        print(f"  Loan ID         :  {CYAN}{loan['loan_id']}{RESET}")
        print(f"  Loan Type       :  {loan['loan_type']} Loan")
        print(f"  Original Amount :  PKR {loan['amount']:,.2f}")
        print(f"  Interest Rate   :  {loan['interest_rate']}% per annum")
        print(f"  Term            :  {loan['term_months']} months")
        print(f"  Monthly Payment :  PKR {loan['monthly_payment']:,.2f}")
        print(f"  Total Payable   :  PKR {loan['total_payment']:,.2f}")
        print(f"  Paid So Far     :  {GREEN}PKR {loan['paid_so_far']:,.2f}{RESET}")
        print(f"  Remaining       :  {RED}PKR {loan['remaining']:,.2f}{RESET}")
        print(f"  Status          :  {GREEN if loan['status']=='Active' else BLUE}{loan['status']}{RESET}")
        print(f"  Applied Date    :  {loan['applied_date']}")
        print(f"  First Due Date  :  {loan['first_due']}")

    print()
    print_line("=", 65)
    wait_enter()

def repay_loan(acc_num):
    """Make loan repayment"""
    clear_screen()
    print_header("LOAN REPAYMENT")
    acc       = accounts[acc_num]
    loan_dict = loans.get(acc_num, {})

    # Find active loans
    active_loans = {}
    count        = 0
    for loan_id in loan_dict:
        if loan_dict[loan_id]["status"] == "Active":
            count                     = count + 1
            active_loans[str(count)]  = loan_id

    if count == 0:
        print_warning("You have no active loans to repay.")
        wait_enter()
        return

    print()
    loan_index = 0
    for key in active_loans:
        loan_index = loan_index + 1
        loan       = loan_dict[active_loans[key]]
        print(f"  {loan_index}.  {loan['loan_type']} Loan  |  Remaining: {RED}PKR {loan['remaining']:,.2f}{RESET}  |  Monthly: PKR {loan['monthly_payment']:,.2f}")

    print()

    while True:
        choice = input("  Select loan number : ").strip()
        if choice in active_loans:
            break
        print_error(f"Please enter a number between 1 and {count}.")

    selected_loan = loan_dict[active_loans[choice]]

    print()
    print(f"  {BOLD}Selected Loan    : {selected_loan['loan_type']}{RESET}")
    print(f"  Monthly Payment  : PKR {selected_loan['monthly_payment']:,.2f}")
    print(f"  Remaining        : {RED}PKR {selected_loan['remaining']:,.2f}{RESET}")
    print(f"  Your Balance     : {GREEN}PKR {acc['balance']:,.2f}{RESET}")
    print()

    amount = 0.0
    while True:
        amt_input = input("  Repayment Amount : PKR ").strip()
        if is_valid_amount(amt_input):
            amount = float(amt_input)
            if amount > acc["balance"]:
                print_error(f"Insufficient balance! Available: PKR {acc['balance']:,.2f}")
            elif amount > selected_loan["remaining"]:
                print_error(f"Cannot pay more than remaining! Remaining: PKR {selected_loan['remaining']:,.2f}")
            else:
                break
        else:
            print_error("Invalid amount.")

    confirm = input("\n  Confirm repayment? (yes/no) : ").strip().lower()
    if confirm != "yes":
        print_warning("Repayment cancelled.")
        wait_enter()
        return

    loading("Processing repayment")

    acc["balance"]                  = acc["balance"] - amount
    selected_loan["remaining"]      = selected_loan["remaining"] - amount
    selected_loan["paid_so_far"]    = selected_loan["paid_so_far"] + amount

    if selected_loan["remaining"] <= 0.01:
        selected_loan["status"]    = "Closed"
        selected_loan["remaining"] = 0.0
        msg = f"Loan {selected_loan['loan_id']} fully repaid and closed!"
        add_notification(acc_num, msg)
        print_success("Congratulations! Loan fully repaid and closed!")
    else:
        add_notification(acc_num, f"Loan repayment of PKR {amount:,.2f}. Remaining: PKR {selected_loan['remaining']:,.2f}")
        print_success(f"Repayment of PKR {amount:,.2f} successful!")

    record_transaction(acc_num, "Loan Repayment", amount, acc["balance"],
                       f"Repayment for {selected_loan['loan_type']} Loan | {selected_loan['loan_id']}")
    wait_enter()

def loan_schedule(acc_num):
    """Show loan repayment schedule"""
    clear_screen()
    print_header("LOAN REPAYMENT SCHEDULE")
    loan_dict = loans.get(acc_num, {})

    if len(loan_dict) == 0:
        print_warning("No loans found.")
        wait_enter()
        return

    active_loans = {}
    count        = 0
    for loan_id in loan_dict:
        if loan_dict[loan_id]["status"] == "Active":
            count                    = count + 1
            active_loans[str(count)] = loan_id

    if count == 0:
        print_warning("No active loans.")
        wait_enter()
        return

    print()
    for key in active_loans:
        loan = loan_dict[active_loans[key]]
        print(f"  {key}.  {loan['loan_type']} Loan (ID: {loan['loan_id']})")

    print()
    choice = input("  Select loan number : ").strip()
    if choice not in active_loans:
        print_error("Invalid choice.")
        wait_enter()
        return

    loan = loan_dict[active_loans[choice]]
    print()
    print_subheader(f"{loan['loan_type']} LOAN — REPAYMENT SCHEDULE")
    print()
    print(f"  Loan Amount    : PKR {loan['amount']:,.2f}")
    print(f"  Interest Rate  : {loan['interest_rate']}% per annum")
    print(f"  Monthly Pmt    : PKR {loan['monthly_payment']:,.2f}")
    print()
    print_line("-", 65)
    print(f"  {'Month':<8}  {'Due Date':<14}  {'Payment':>12}  {'Principal':>12}  {'Balance':>12}")
    print_line("-", 65)

    balance       = loan["amount"]
    monthly_rate  = loan["interest_rate"] / 100.0 / 12.0
    current_date  = datetime.datetime.now()
    month_num     = 0

    while month_num < loan["term_months"]:
        month_num    = month_num + 1
        interest_pmt = balance * monthly_rate
        principal    = loan["monthly_payment"] - interest_pmt
        balance      = balance - principal
        if balance < 0:
            balance = 0.0

        due_date = (current_date + datetime.timedelta(days=30 * month_num)).strftime("%Y-%m-%d")
        print(f"  {month_num:<8}  {due_date:<14}  PKR{loan['monthly_payment']:>9,.2f}  PKR{principal:>9,.2f}  PKR{balance:>9,.2f}")

        if month_num >= 12:
            print(f"  ... (showing first 12 of {loan['term_months']} months)")
            break

    print_line("-", 65)
    wait_enter()

# ================================================================
#                     FIXED DEPOSIT
# ================================================================

def apply_fixed_deposit(acc_num):
    """Apply for a fixed deposit"""
    clear_screen()
    print_header("FIXED DEPOSIT SCHEME — BANK OF BALOCHISTAN")
    acc = accounts[acc_num]
    print()
    print(f"  Current Balance : {GREEN}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print()
    print(f"  {BOLD}Fixed Deposit Interest Rates:{RESET}")
    print()
    print("  ┌────────────────┬──────────────────────────────┐")
    print("  │  Duration      │  Interest Rate (per annum)   │")
    print("  ├────────────────┼──────────────────────────────┤")
    print("  │  1. 3 months   │  6.0%                        │")
    print("  │  2. 6 months   │  7.5%                        │")
    print("  │  3. 12 months  │  9.0%                        │")
    print("  │  4. 24 months  │  11.0%                       │")
    print("  │  5. 36 months  │  12.5%                       │")
    print("  │  6. 60 months  │  14.0%                       │")
    print("  └────────────────┴──────────────────────────────┘")
    print()

    fd_duration = 0
    fd_rate     = 0.0

    while True:
        dur_choice = input("  Choose duration (1-6) : ").strip()
        if dur_choice == "1":
            fd_duration = 3
            fd_rate     = 6.0
            break
        elif dur_choice == "2":
            fd_duration = 6
            fd_rate     = 7.5
            break
        elif dur_choice == "3":
            fd_duration = 12
            fd_rate     = 9.0
            break
        elif dur_choice == "4":
            fd_duration = 24
            fd_rate     = 11.0
            break
        elif dur_choice == "5":
            fd_duration = 36
            fd_rate     = 12.5
            break
        elif dur_choice == "6":
            fd_duration = 60
            fd_rate     = 14.0
            break
        else:
            print_error("Please choose a number between 1 and 6.")

    fd_amount = 0.0
    while True:
        amt_input = input(f"\n  FD Amount (min {acc['currency']} {MIN_FD:,}) : ").strip()
        if is_valid_amount(amt_input):
            fd_amount = float(amt_input)
            if fd_amount < MIN_FD:
                print_error(f"Minimum FD amount is {acc['currency']} {MIN_FD:,}.")
            elif fd_amount > acc["balance"]:
                print_error(f"Insufficient balance! Available: {acc['currency']} {acc['balance']:,.2f}")
            else:
                break
        else:
            print_error("Invalid amount.")

    # Calculate
    fd_interest    = fd_amount * fd_rate / 100.0 * fd_duration / 12.0
    fd_maturity    = fd_amount + fd_interest
    maturity_date  = (datetime.datetime.now() + datetime.timedelta(days=fd_duration * 30)).strftime("%Y-%m-%d")

    print()
    print_line("-", 65)
    print(f"  {BOLD}Fixed Deposit Summary:{RESET}")
    print_line("-", 65)
    print(f"  FD Amount        :  {acc['currency']} {fd_amount:,.2f}")
    print(f"  Duration         :  {fd_duration} months")
    print(f"  Interest Rate    :  {fd_rate}% per annum")
    print(f"  Interest Earned  :  {GREEN}{acc['currency']} {fd_interest:,.2f}{RESET}")
    print(f"  Maturity Amount  :  {GREEN}{BOLD}{acc['currency']} {fd_maturity:,.2f}{RESET}")
    print(f"  Maturity Date    :  {maturity_date}")
    print_line("-", 65)

    pin_input = input("\n  Enter PIN to confirm : ").strip()
    if pin_input != acc["pin"]:
        print_error("Wrong PIN! Application cancelled.")
        wait_enter()
        return

    confirm = input("  Confirm FD creation? (yes/no) : ").strip().lower()
    if confirm != "yes":
        print_warning("FD creation cancelled.")
        wait_enter()
        return

    loading("Creating Fixed Deposit")

    acc["balance"] = acc["balance"] - fd_amount
    fd_id          = generate_fd_id()

    if acc_num not in fixed_deposits:
        fixed_deposits[acc_num] = {}

    fixed_deposits[acc_num][fd_id] = {
        "fd_id"          : fd_id,
        "amount"         : fd_amount,
        "duration"       : fd_duration,
        "rate"           : fd_rate,
        "interest"       : fd_interest,
        "maturity_amount": fd_maturity,
        "maturity_date"  : maturity_date,
        "status"         : "Active",
        "created_date"   : get_date()
    }

    record_transaction(acc_num, "FD Created", fd_amount, acc["balance"],
                       f"Fixed Deposit | ID: {fd_id} | {fd_duration} months")
    add_notification(acc_num, f"Fixed Deposit of {acc['currency']} {fd_amount:,.2f} created. Matures on {maturity_date}.")

    clear_screen()
    print_header("FIXED DEPOSIT CREATED!")
    print()
    print(f"  {GREEN}{BOLD}✔  Fixed Deposit created successfully!{RESET}")
    print()
    print(f"  FD ID            :  {CYAN}{fd_id}{RESET}")
    print(f"  Amount           :  {acc['currency']} {fd_amount:,.2f}")
    print(f"  Maturity Amount  :  {GREEN}{BOLD}{acc['currency']} {fd_maturity:,.2f}{RESET}")
    print(f"  Maturity Date    :  {maturity_date}")
    print(f"  Your Balance     :  {acc['currency']} {acc['balance']:,.2f}")
    wait_enter()

def my_fixed_deposits(acc_num):
    """View all fixed deposits"""
    clear_screen()
    print_header("MY FIXED DEPOSITS")
    acc    = accounts[acc_num]
    fd_all = fixed_deposits.get(acc_num, {})

    if len(fd_all) == 0:
        print_warning("You have no fixed deposits.")
        wait_enter()
        return

    count = 0
    for fd_id in fd_all:
        count = count + 1
        fd    = fd_all[fd_id]
        print()
        print(f"  {BOLD}FD #{count}{RESET}")
        print_line("-", 65)
        print(f"  FD ID           :  {CYAN}{fd['fd_id']}{RESET}")
        print(f"  Amount          :  {acc['currency']} {fd['amount']:,.2f}")
        print(f"  Duration        :  {fd['duration']} months")
        print(f"  Interest Rate   :  {fd['rate']}%")
        print(f"  Interest Earned :  {GREEN}{acc['currency']} {fd['interest']:,.2f}{RESET}")
        print(f"  Maturity Amount :  {GREEN}{BOLD}{acc['currency']} {fd['maturity_amount']:,.2f}{RESET}")
        print(f"  Maturity Date   :  {fd['maturity_date']}")
        print(f"  Status          :  {GREEN if fd['status']=='Active' else BLUE}{fd['status']}{RESET}")
        print(f"  Created Date    :  {fd['created_date']}")

    print()
    print_line("=", 65)
    wait_enter()

# ================================================================
#                     MANAGE BENEFICIARIES
# ================================================================

def manage_beneficiaries(acc_num):
    """Beneficiary management menu"""
    while True:
        clear_screen()
        print_header("MANAGE BENEFICIARIES")
        print()
        print("    1.  Add New Beneficiary")
        print("    2.  View All Beneficiaries")
        print("    3.  Remove a Beneficiary")
        print("    4.  Go Back")
        print()

        choice = input("  Enter choice (1-4) : ").strip()

        if   choice == "1": add_beneficiary(acc_num)
        elif choice == "2": view_beneficiaries(acc_num)
        elif choice == "3": remove_beneficiary(acc_num)
        elif choice == "4": break
        else:
            print_error("Invalid choice.")
            wait_enter()

def add_beneficiary(acc_num):
    """Add a beneficiary"""
    clear_screen()
    print_header("ADD BENEFICIARY")
    print()

    while True:
        bene_acc = input("  Enter Beneficiary Account Number : ").strip()
        if bene_acc == acc_num:
            print_error("You cannot add your own account as beneficiary.")
        elif bene_acc not in accounts:
            print_error("Account not found!")
        elif accounts[bene_acc]["status"] != "Active":
            print_error("This account is not active.")
        else:
            break

    bene_account = accounts[bene_acc]

    # Check for duplicate
    already_exists = False
    for bene_id in beneficiaries.get(acc_num, {}):
        if beneficiaries[acc_num][bene_id]["acc_num"] == bene_acc:
            already_exists = True
            break

    if already_exists:
        print_warning("This account is already in your beneficiary list.")
        wait_enter()
        return

    print(f"\n  Account Holder  :  {bene_account['full_name']}")
    print(f"  Account Number  :  {mask_account(bene_acc)}")
    print(f"  Account Type    :  {bene_account['account_type']}")
    print()

    nickname = input("  Enter a nickname for this beneficiary : ").strip()
    if nickname == "":
        nickname = bene_account["full_name"]

    confirm = input("  Add this beneficiary? (yes/no) : ").strip().lower()
    if confirm != "yes":
        print_warning("Cancelled.")
        wait_enter()
        return

    if acc_num not in beneficiaries:
        beneficiaries[acc_num] = {}

    bene_id = "B" + str(random.randint(10000, 99999))
    beneficiaries[acc_num][bene_id] = {
        "bene_id"  : bene_id,
        "nickname" : nickname,
        "name"     : bene_account["full_name"],
        "acc_num"  : bene_acc,
        "added_on" : get_date()
    }

    print_success(f"{nickname} added as beneficiary successfully!")
    wait_enter()

def view_beneficiaries(acc_num):
    """View all beneficiaries"""
    clear_screen()
    print_header("MY BENEFICIARIES")
    bene_dict = beneficiaries.get(acc_num, {})

    if len(bene_dict) == 0:
        print_warning("No beneficiaries found.")
        wait_enter()
        return

    print()
    print_line("-", 65)
    print(f"  {'#':<5}  {'Nickname':<20}  {'Account Holder':<22}  {'Added On'}")
    print_line("-", 65)

    count = 0
    for bene_id in bene_dict:
        count = count + 1
        b     = bene_dict[bene_id]
        print(f"  {count:<5}  {b['nickname']:<20}  {b['name']:<22}  {b['added_on']}")

    print_line("-", 65)
    wait_enter()

def remove_beneficiary(acc_num):
    """Remove a beneficiary"""
    clear_screen()
    print_header("REMOVE BENEFICIARY")
    bene_dict = beneficiaries.get(acc_num, {})

    if len(bene_dict) == 0:
        print_warning("No beneficiaries to remove.")
        wait_enter()
        return

    count      = 0
    key_map    = {}
    for bene_id in bene_dict:
        count         = count + 1
        key_map[str(count)] = bene_id
        b             = bene_dict[bene_id]
        print(f"  {count}.  {b['nickname']}  ({b['name']})")

    print()
    while True:
        choice = input("  Select number to remove (0 = cancel) : ").strip()
        if choice == "0":
            return
        if choice in key_map:
            to_remove = key_map[choice]
            removed   = bene_dict.pop(to_remove)
            print_success(f"{removed['nickname']} removed from beneficiaries.")
            break
        else:
            print_error(f"Enter a number between 1 and {count}.")

    wait_enter()

# ================================================================
#                     CHEQUE BOOK SERVICES
# ================================================================

def cheque_book_menu(acc_num):
    """Cheque book menu"""
    while True:
        clear_screen()
        print_header("CHEQUE BOOK SERVICES")
        print()
        print("    1.  Request Cheque Book")
        print("    2.  View My Cheque Books")
        print("    3.  Go Back")
        print()

        choice = input("  Enter choice (1-3) : ").strip()

        if   choice == "1": request_cheque_book(acc_num)
        elif choice == "2": view_cheque_books(acc_num)
        elif choice == "3": break
        else:
            print_error("Invalid choice.")
            wait_enter()

def request_cheque_book(acc_num):
    """Request a new cheque book"""
    clear_screen()
    print_header("REQUEST CHEQUE BOOK")
    acc = accounts[acc_num]

    if acc["account_type"] == "Student":
        print_warning("Cheque book is not available for Student accounts.")
        wait_enter()
        return

    print()
    print("  Cheque Book Options:")
    print()
    print("    1.  25-leaf cheque book  (Fee: PKR 200)")
    print("    2.  50-leaf cheque book  (Fee: PKR 350)")
    print("    3.  100-leaf cheque book (Fee: PKR 600)")
    print()

    chq_leaves = 0
    chq_fee    = 0.0

    while True:
        c_choice = input("  Choose option (1-3) : ").strip()
        if c_choice == "1":
            chq_leaves = 25
            chq_fee    = 200.0
            break
        elif c_choice == "2":
            chq_leaves = 50
            chq_fee    = 350.0
            break
        elif c_choice == "3":
            chq_leaves = 100
            chq_fee    = 600.0
            break
        else:
            print_error("Please choose 1, 2, or 3.")

    print()
    print(f"  Cheque book fee : PKR {chq_fee:,.2f}")
    print(f"  Your balance    : PKR {acc['balance']:,.2f}")

    if acc["balance"] < chq_fee:
        print_error("Insufficient balance to pay cheque book fee.")
        wait_enter()
        return

    pin_input = input("\n  Enter PIN to confirm : ").strip()
    if pin_input != acc["pin"]:
        print_error("Wrong PIN!")
        wait_enter()
        return

    confirm = input("  Confirm request? (yes/no) : ").strip().lower()
    if confirm != "yes":
        print_warning("Request cancelled.")
        wait_enter()
        return

    loading("Processing cheque book request")

    acc["balance"] = acc["balance"] - chq_fee
    chq_id         = generate_cheque_id()

    if acc_num not in cheque_books:
        cheque_books[acc_num] = {}

    cheque_books[acc_num][chq_id] = {
        "chq_id"      : chq_id,
        "leaves"      : chq_leaves,
        "fee_paid"    : chq_fee,
        "status"      : "Active",
        "issued_date" : get_date()
    }

    record_transaction(acc_num, "Cheque Book Fee", chq_fee, acc["balance"],
                       f"Cheque book fee | {chq_leaves} leaves | ID: {chq_id}")
    add_notification(acc_num, f"Cheque book ({chq_leaves} leaves) issued. ID: {chq_id}")

    print_success(f"Cheque book requested! ID: {chq_id}")
    print(f"  Cheque book will be delivered within 5-7 working days.")
    wait_enter()

def view_cheque_books(acc_num):
    """View cheque books"""
    clear_screen()
    print_header("MY CHEQUE BOOKS")
    chq_dict = cheque_books.get(acc_num, {})

    if len(chq_dict) == 0:
        print_warning("No cheque books found.")
        wait_enter()
        return

    count = 0
    for chq_id in chq_dict:
        count = count + 1
        chq   = chq_dict[chq_id]
        print()
        print(f"  {BOLD}Cheque Book #{count}{RESET}")
        print_line("-", 65)
        print(f"  ID          :  {CYAN}{chq['chq_id']}{RESET}")
        print(f"  Leaves      :  {chq['leaves']}")
        print(f"  Fee Paid    :  PKR {chq['fee_paid']:,.2f}")
        print(f"  Status      :  {GREEN if chq['status']=='Active' else RED}{chq['status']}{RESET}")
        print(f"  Issued Date :  {chq['issued_date']}")

    print()
    print_line("=", 65)
    wait_enter()

# ================================================================
#                     NOTIFICATIONS
# ================================================================

def view_notifications(acc_num):
    """View account notifications"""
    clear_screen()
    print_header("NOTIFICATIONS")
    notif_dict = notifications.get(acc_num, {})

    if len(notif_dict) == 0:
        print_warning("No notifications found.")
        wait_enter()
        return

    count = 0
    for notif_id in notif_dict:
        count  = count + 1
        notif  = notif_dict[notif_id]
        status = "" if notif["read"] else f" {YELLOW}[NEW]{RESET}"
        print()
        print(f"  {BOLD}#{count}{RESET}{status}")
        print(f"  {notif['date']}")
        print(f"  {notif['message']}")
        print_line("-", 65)
        notif["read"] = True

    wait_enter()

# ================================================================
#                     INTEREST CALCULATOR
# ================================================================

def interest_calculator():
    """Calculate simple or compound interest"""
    while True:
        clear_screen()
        print_header("INTEREST CALCULATOR")
        print()
        print("    1.  Simple Interest")
        print("    2.  Compound Interest")
        print("    3.  Go Back")
        print()

        choice = input("  Enter choice (1-3) : ").strip()

        if choice == "3":
            break

        if choice != "1" and choice != "2":
            print_error("Invalid choice.")
            wait_enter()
            continue

        principal = 0.0
        while True:
            p_input = input("\n  Principal Amount (PKR) : ").strip()
            if is_valid_amount(p_input):
                principal = float(p_input)
                break
            print_error("Invalid amount.")

        rate = 0.0
        while True:
            r_input = input("  Annual Interest Rate (%) : ").strip()
            if is_valid_amount(r_input):
                rate = float(r_input)
                break
            print_error("Invalid rate.")

        years = 0.0
        while True:
            y_input = input("  Time Period (years) : ").strip()
            if is_valid_amount(y_input):
                years = float(y_input)
                break
            print_error("Invalid time period.")

        print()
        print_line("-", 65)

        if choice == "1":
            interest = principal * rate / 100.0 * years
            total    = principal + interest
            print(f"  {BOLD}Simple Interest Calculation:{RESET}")
            print_line("-", 65)
            print(f"  Principal       :  PKR {principal:,.2f}")
            print(f"  Rate            :  {rate}% per annum")
            print(f"  Time            :  {years} year(s)")
            print(f"  Simple Interest :  {GREEN}PKR {interest:,.2f}{RESET}")
            print(f"  Total Amount    :  {GREEN}{BOLD}PKR {total:,.2f}{RESET}")

        elif choice == "2":
            total    = principal * (1 + rate / 100.0) ** years
            interest = total - principal
            print(f"  {BOLD}Compound Interest Calculation:{RESET}")
            print_line("-", 65)
            print(f"  Principal         :  PKR {principal:,.2f}")
            print(f"  Rate              :  {rate}% per annum")
            print(f"  Time              :  {years} year(s)")
            print(f"  Compound Interest :  {GREEN}PKR {interest:,.2f}{RESET}")
            print(f"  Total Amount      :  {GREEN}{BOLD}PKR {total:,.2f}{RESET}")

        print_line("-", 65)
        wait_enter()

# ================================================================
#                     CURRENCY CONVERTER
# ================================================================

def currency_converter():
    """Convert PKR to other currencies"""
    clear_screen()
    print_header("CURRENCY CONVERTER — BANK OF BALOCHISTAN")
    print()
    print(f"  {YELLOW}Note: Rates are approximate. Actual rates may vary.{RESET}")
    print(f"  {YELLOW}Contact us at {BANK_PHONE} for live rates.{RESET}")
    print()

    # Exchange rates (PKR base)
    rate_usd = 0.00357
    rate_eur = 0.00328
    rate_gbp = 0.00281
    rate_sar = 0.01339
    rate_aed = 0.01311
    rate_cad = 0.00484
    rate_aud = 0.00543
    rate_jpy = 0.53800
    rate_cny = 0.02590
    rate_inr = 0.30000
    rate_kwd = 0.00110
    rate_qar = 0.01300

    amount = 0.0
    while True:
        amt_input = input("  Enter amount in PKR : ").strip()
        if is_valid_amount(amt_input):
            amount = float(amt_input)
            break
        print_error("Invalid amount.")

    print()
    print_line("-", 65)
    print(f"  {BOLD}PKR {amount:,.2f} is equal to:{RESET}")
    print_line("-", 65)
    print(f"  {'Currency':<30}  {'Amount':>15}")
    print_line("-", 65)
    print(f"  {'US Dollar (USD)':<30}  {'USD':>3} {amount * rate_usd:>10,.4f}")
    print(f"  {'Euro (EUR)':<30}  {'EUR':>3} {amount * rate_eur:>10,.4f}")
    print(f"  {'British Pound (GBP)':<30}  {'GBP':>3} {amount * rate_gbp:>10,.4f}")
    print(f"  {'Saudi Riyal (SAR)':<30}  {'SAR':>3} {amount * rate_sar:>10,.4f}")
    print(f"  {'UAE Dirham (AED)':<30}  {'AED':>3} {amount * rate_aed:>10,.4f}")
    print(f"  {'Canadian Dollar (CAD)':<30}  {'CAD':>3} {amount * rate_cad:>10,.4f}")
    print(f"  {'Australian Dollar (AUD)':<30}  {'AUD':>3} {amount * rate_aud:>10,.4f}")
    print(f"  {'Japanese Yen (JPY)':<30}  {'JPY':>3} {amount * rate_jpy:>10,.4f}")
    print(f"  {'Chinese Yuan (CNY)':<30}  {'CNY':>3} {amount * rate_cny:>10,.4f}")
    print(f"  {'Indian Rupee (INR)':<30}  {'INR':>3} {amount * rate_inr:>10,.4f}")
    print(f"  {'Kuwaiti Dinar (KWD)':<30}  {'KWD':>3} {amount * rate_kwd:>10,.4f}")
    print(f"  {'Qatari Riyal (QAR)':<30}  {'QAR':>3} {amount * rate_qar:>10,.4f}")
    print_line("-", 65)
    wait_enter()

# ================================================================
#                     EMI CALCULATOR
# ================================================================

def emi_calculator():
    """Calculate EMI for any loan"""
    clear_screen()
    print_header("EMI CALCULATOR")
    print()
    print(f"  {CYAN}Calculate your monthly installment for any loan.{RESET}")
    print()

    principal = 0.0
    while True:
        p_input = input("  Loan Amount (PKR)      : ").strip()
        if is_valid_amount(p_input):
            principal = float(p_input)
            break
        print_error("Invalid amount.")

    rate = 0.0
    while True:
        r_input = input("  Annual Interest Rate (%) : ").strip()
        if is_valid_amount(r_input):
            rate = float(r_input)
            break
        print_error("Invalid rate.")

    months = 0
    while True:
        try:
            m_input = input("  Loan Term (months)     : ").strip()
            months  = int(m_input)
            if months > 0:
                break
            print_error("Months must be positive.")
        except:
            print_error("Enter a valid whole number.")

    monthly_rate    = rate / 100.0 / 12.0
    monthly_emi     = principal * (monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
    total_payment   = monthly_emi * months
    total_interest  = total_payment - principal

    print()
    print_line("-", 65)
    print(f"  {BOLD}EMI Calculation Result:{RESET}")
    print_line("-", 65)
    print(f"  Loan Amount       :  PKR {principal:,.2f}")
    print(f"  Interest Rate     :  {rate}% per annum")
    print(f"  Loan Term         :  {months} months")
    print(f"  Monthly EMI       :  {GREEN}{BOLD}PKR {monthly_emi:,.2f}{RESET}")
    print(f"  Total Interest    :  {RED}PKR {total_interest:,.2f}{RESET}")
    print(f"  Total Payable     :  PKR {total_payment:,.2f}")
    print_line("-", 65)
    wait_enter()

# ================================================================
#                     ADMIN LOGIN
# ================================================================

def admin_login():
    """Admin login for Baloch Khan KB"""
    clear_screen()
    print_header(f"ADMIN LOGIN — {ADMIN_NAME.upper()}")
    print()
    print(f"  {YELLOW}This section is restricted to authorized personnel only.{RESET}")
    print()

    username = input("  Admin Username : ").strip()
    password = input("  Admin Password : ").strip()

    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        loading("Logging into Admin Panel")
        print_success(f"Welcome, {ADMIN_NAME}!")
        time.sleep(1)
        admin_dashboard()
    else:
        print_error("Invalid admin credentials! Access Denied.")
        print_warning("Unauthorized access attempts are logged.")
        wait_enter()

# ================================================================
#                     ADMIN DASHBOARD
# ================================================================

def admin_dashboard():
    """Admin main dashboard"""
    while True:
        clear_screen()
        print_header(f"ADMIN PANEL — {ADMIN_NAME.upper()}")
        print()
        print(f"  {CYAN}Date/Time       : {get_datetime()}{RESET}")
        print(f"  {CYAN}Total Accounts  : {len(accounts)}{RESET}")
        print(f"  {CYAN}Active Accounts : {count_active_accounts()}{RESET}")
        print(f"  {CYAN}Total Loans     : {count_all_loans()}{RESET}")
        print(f"  {CYAN}Total Cards     : {count_all_cards()}{RESET}")
        print(f"  {CYAN}Bank Balance    : PKR {get_total_bank_balance():,.2f}{RESET}")
        print()
        print_line("-", 65)
        print(f"  {BOLD}ADMIN MENU{RESET}")
        print_line("-", 65)
        print()
        print(f"  {GREEN}  1.{RESET}  View All Accounts")
        print(f"  {GREEN}  2.{RESET}  Search Account")
        print(f"  {GREEN}  3.{RESET}  View Account Full Details")
        print(f"  {GREEN}  4.{RESET}  Block Account")
        print(f"  {GREEN}  5.{RESET}  Unblock Account")
        print(f"  {GREEN}  6.{RESET}  Freeze Account")
        print(f"  {GREEN}  7.{RESET}  Close Account")
        print(f"  {GREEN}  8.{RESET}  View Account Transactions")
        print(f"  {GREEN}  9.{RESET}  View All Loans")
        print(f"  {GREEN} 10.{RESET}  View All Debit Cards")
        print(f"  {GREEN} 11.{RESET}  View All Fixed Deposits")
        print(f"  {GREEN} 12.{RESET}  Bank Summary Report")
        print(f"  {GREEN} 13.{RESET}  Add Sample Test Accounts")
        print(f"  {GREEN} 14.{RESET}  Delete Account")
        print(f"  {GREEN} 15.{RESET}  Send Notification to Account")
        print(f"  {GREEN} 16.{RESET}  View Admin Profile")
        print(f"  {RED}  17.{RESET}  Logout from Admin")
        print()
        print_line("=", 65)

        choice = input(f"\n{YELLOW}  Enter choice (1-17): {RESET}").strip()

        if   choice == "1":  admin_view_all_accounts()
        elif choice == "2":  admin_search_account()
        elif choice == "3":  admin_view_account_details()
        elif choice == "4":  admin_block_account()
        elif choice == "5":  admin_unblock_account()
        elif choice == "6":  admin_freeze_account()
        elif choice == "7":  admin_close_account()
        elif choice == "8":  admin_view_transactions()
        elif choice == "9":  admin_view_all_loans()
        elif choice == "10": admin_view_all_cards()
        elif choice == "11": admin_view_all_fds()
        elif choice == "12": admin_bank_summary()
        elif choice == "13": admin_add_sample_data()
        elif choice == "14": admin_delete_account()
        elif choice == "15": admin_send_notification()
        elif choice == "16": admin_view_profile()
        elif choice == "17":
            print_success(f"Admin {ADMIN_NAME} logged out successfully.")
            time.sleep(1)
            break
        else:
            print_error("Invalid choice. Please enter 1 to 17.")
            wait_enter()

# ================================================================
#                     ADMIN FUNCTIONS
# ================================================================

def admin_view_all_accounts():
    """View all accounts in the system"""
    clear_screen()
    print_header("ALL ACCOUNTS — BANK OF BALOCHISTAN")

    if len(accounts) == 0:
        print_warning("No accounts found in the system.")
        wait_enter()
        return

    print()
    print_line("-", 65)
    print(f"  {'Acc Number':<13}  {'Name':<22}  {'Type':<10}  {'Balance':>12}  {'Status'}")
    print_line("-", 65)

    for acc_num in accounts:
        acc          = accounts[acc_num]
        status_color = GREEN if acc["status"] == "Active" else RED
        print(f"  {acc_num:<13}  {acc['full_name']:<22}  {acc['account_type']:<10}  "
              f"{acc['currency']}{acc['balance']:>9,.2f}  {status_color}{acc['status']}{RESET}")

    print_line("-", 65)
    print(f"\n  Total Accounts : {len(accounts)}")
    print(f"  Active         : {count_active_accounts()}")
    print(f"  Blocked        : {count_blocked_accounts()}")
    wait_enter()

def admin_search_account():
    """Search for accounts"""
    clear_screen()
    print_header("SEARCH ACCOUNT")
    print()
    print("  Search by:")
    print()
    print("    1.  Account Number")
    print("    2.  Full Name")
    print("    3.  CNIC")
    print("    4.  Phone Number")
    print("    5.  City")
    print()

    choice = input("  Choose search type (1-5) : ").strip()
    query  = input("  Enter search value       : ").strip().lower()

    results_found = 0
    print()
    print_line("-", 65)

    for acc_num in accounts:
        acc   = accounts[acc_num]
        match = False

        if choice == "1" and query in acc_num:
            match = True
        elif choice == "2" and query in acc["full_name"].lower():
            match = True
        elif choice == "3" and query in acc["cnic"]:
            match = True
        elif choice == "4" and query in acc["phone"]:
            match = True
        elif choice == "5" and query in acc["city"].lower():
            match = True

        if match:
            results_found = results_found + 1
            status_color  = GREEN if acc["status"] == "Active" else RED
            print(f"  Account No   :  {CYAN}{acc_num}{RESET}")
            print(f"  Name         :  {acc['full_name']}")
            print(f"  Type         :  {acc['account_type']}")
            print(f"  Balance      :  {acc['currency']} {acc['balance']:,.2f}")
            print(f"  Phone        :  {acc['phone']}")
            print(f"  Status       :  {status_color}{acc['status']}{RESET}")
            print_line("-", 65)

    if results_found == 0:
        print_warning("No matching accounts found.")
    else:
        print(f"\n  Total Results : {results_found}")

    wait_enter()

def admin_view_account_details():
    """View complete account details"""
    clear_screen()
    print_header("ACCOUNT FULL DETAILS")
    print()

    acc_num = input("  Enter Account Number : ").strip()

    if acc_num not in accounts:
        print_error("Account not found!")
        wait_enter()
        return

    acc = accounts[acc_num]
    print()
    print_subheader("PERSONAL DETAILS")
    print()
    print(f"  Full Name       :  {acc['full_name']}")
    print(f"  Father's Name   :  {acc['father_name']}")
    print(f"  Mother's Name   :  {acc['mother_name']}")
    print(f"  Date of Birth   :  {acc['date_of_birth']}")
    print(f"  Gender          :  {acc['gender']}")
    print(f"  CNIC            :  {acc['cnic']}")
    print(f"  Phone           :  {acc['phone']}")
    print(f"  Alt Phone       :  {acc['alt_phone']}")
    print(f"  Email           :  {acc['email']}")
    print(f"  Address         :  {acc['address']}")
    print(f"  City            :  {acc['city']}")
    print(f"  Occupation      :  {acc['occupation']}")
    print()
    print_subheader("ACCOUNT DETAILS")
    print()
    print(f"  Account Number  :  {CYAN}{acc_num}{RESET}")
    print(f"  Account Type    :  {acc['account_type']}")
    print(f"  Currency        :  {acc['currency']}")
    print(f"  Balance         :  {GREEN}{acc['currency']} {acc['balance']:,.2f}{RESET}")
    print(f"  Status          :  {GREEN if acc['status']=='Active' else RED}{acc['status']}{RESET}")
    print(f"  Date Opened     :  {acc['created_date']}")
    print(f"  Last Login      :  {acc['last_login']}")
    print(f"  Wrong Attempts  :  {acc['wrong_attempts']}")
    print(f"  Total TXNs      :  {get_account_transaction_count(acc_num)}")
    print()
    print_line("=", 65)
    wait_enter()

def admin_block_account():
    """Block an account"""
    clear_screen()
    print_header("BLOCK ACCOUNT")
    print()

    acc_num = input("  Enter Account Number : ").strip()
    if acc_num not in accounts:
        print_error("Account not found!")
        wait_enter()
        return

    acc = accounts[acc_num]
    print(f"\n  Account  :  {acc['full_name']} ({acc_num})")
    print(f"  Status   :  {GREEN if acc['status']=='Active' else RED}{acc['status']}{RESET}")

    if acc["status"] == "Blocked":
        print_warning("Account is already blocked.")
        wait_enter()
        return

    reason  = input("\n  Reason for blocking : ").strip()
    confirm = input("  Block this account? (yes/no) : ").strip().lower()

    if confirm == "yes":
        acc["status"] = "Blocked"
        add_notification(acc_num, f"Your account has been blocked. Reason: {reason}. Contact: {BANK_PHONE}")
        print_success(f"Account {acc_num} blocked successfully.")
    else:
        print_warning("Operation cancelled.")
    wait_enter()

def admin_unblock_account():
    """Unblock an account"""
    clear_screen()
    print_header("UNBLOCK ACCOUNT")
    print()

    acc_num = input("  Enter Account Number : ").strip()
    if acc_num not in accounts:
        print_error("Account not found!")
        wait_enter()
        return

    acc = accounts[acc_num]
    print(f"\n  Account  :  {acc['full_name']} ({acc_num})")
    print(f"  Status   :  {GREEN if acc['status']=='Active' else RED}{acc['status']}{RESET}")

    if acc["status"] == "Active":
        print_warning("Account is already active.")
        wait_enter()
        return

    confirm = input("  Unblock this account? (yes/no) : ").strip().lower()
    if confirm == "yes":
        acc["status"]         = "Active"
        acc["wrong_attempts"] = 0
        add_notification(acc_num, "Your account has been unblocked. You can login now.")
        print_success(f"Account {acc_num} unblocked successfully.")
    else:
        print_warning("Operation cancelled.")
    wait_enter()

def admin_freeze_account():
    """Freeze an account"""
    clear_screen()
    print_header("FREEZE ACCOUNT")
    print()

    acc_num = input("  Enter Account Number : ").strip()
    if acc_num not in accounts:
        print_error("Account not found!")
        wait_enter()
        return

    acc = accounts[acc_num]
    print(f"\n  Account  :  {acc['full_name']} ({acc_num})")

    reason  = input("\n  Reason for freezing : ").strip()
    confirm = input("  Freeze this account? (yes/no) : ").strip().lower()

    if confirm == "yes":
        acc["status"] = "Frozen"
        add_notification(acc_num, f"Your account has been frozen. Reason: {reason}. Contact: {BANK_PHONE}")
        print_success(f"Account {acc_num} frozen.")
    else:
        print_warning("Cancelled.")
    wait_enter()

def admin_close_account():
    """Close an account"""
    clear_screen()
    print_header("CLOSE ACCOUNT")
    print()

    acc_num = input("  Enter Account Number : ").strip()
    if acc_num not in accounts:
        print_error("Account not found!")
        wait_enter()
        return

    acc = accounts[acc_num]
    print(f"\n  Account  :  {acc['full_name']}")
    print(f"  Balance  :  {acc['currency']} {acc['balance']:,.2f}")
    print(f"\n  {YELLOW}⚠  Closing account will set status to Closed.{RESET}")

    confirm = input("\n  Close this account? (yes/no) : ").strip().lower()
    if confirm == "yes":
        acc["status"] = "Closed"
        add_notification(acc_num, "Your account has been closed. Visit branch for balance settlement.")
        print_success(f"Account {acc_num} closed.")
    else:
        print_warning("Cancelled.")
    wait_enter()

def admin_view_transactions():
    """View transactions for any account"""
    clear_screen()
    print_header("VIEW ACCOUNT TRANSACTIONS")
    print()

    acc_num = input("  Enter Account Number : ").strip()
    if acc_num not in accounts:
        print_error("Account not found!")
        wait_enter()
        return

    txn_dict = transactions.get(acc_num, {})
    acc      = accounts[acc_num]

    print(f"\n  Account  :  {acc['full_name']} ({acc_num})")
    print(f"  Balance  :  {acc['currency']} {acc['balance']:,.2f}")
    print(f"  Total Transactions : {get_account_transaction_count(acc_num)}")
    print()

    if len(txn_dict) == 0:
        print_warning("No transactions found.")
        wait_enter()
        return

    print_line("-", 65)
    print(f"  {'TXN ID':<12}  {'Type':<20}  {'Amount':>10}  {'Balance':>10}  Date")
    print_line("-", 65)

    for txn_id in txn_dict:
        txn = txn_dict[txn_id]
        t   = txn["type"]
        amt = txn["amount"]
        bal = txn["balance"]
        dt  = txn["date"]
        tid = txn["txn_id"]

        if t == "Deposit" or t == "Transfer Received" or t == "Account Opening" or t == "Loan Disbursed":
            color = GREEN
        else:
            color = RED

        print(f"  {tid:<12}  {t:<20}  {color}{acc['currency']}{amt:>7,.2f}{RESET}  {acc['currency']}{bal:>7,.2f}  {dt}")

    print_line("-", 65)
    wait_enter()

def admin_view_all_loans():
    """View all loans in the system"""
    clear_screen()
    print_header("ALL LOANS — BANK OF BALOCHISTAN")

    total_loans  = count_all_loans()
    active_loans = count_active_loans()

    if total_loans == 0:
        print_warning("No loans found.")
        wait_enter()
        return

    print(f"\n  Total Loans  : {total_loans}")
    print(f"  Active Loans : {active_loans}")
    print()
    print_line("-", 65)

    for acc_num in loans:
        acc = accounts[acc_num]
        for loan_id in loans[acc_num]:
            loan   = loans[acc_num][loan_id]
            status = GREEN if loan["status"] == "Active" else BLUE
            print()
            print(f"  {BOLD}{acc['full_name']}  ({acc_num}){RESET}")
            print(f"  Loan ID   :  {CYAN}{loan['loan_id']}{RESET}")
            print(f"  Type      :  {loan['loan_type']}")
            print(f"  Amount    :  PKR {loan['amount']:,.2f}")
            print(f"  Remaining :  {RED}PKR {loan['remaining']:,.2f}{RESET}")
            print(f"  Status    :  {status}{loan['status']}{RESET}")
            print_line("-", 65)

    print(f"\n  Total Loan Amount  : PKR {get_total_active_loans():,.2f}")
    wait_enter()

def admin_view_all_cards():
    """View all issued cards"""
    clear_screen()
    print_header("ALL DEBIT CARDS — BANK OF BALOCHISTAN")

    if len(cards) == 0:
        print_warning("No cards issued yet.")
        wait_enter()
        return

    print()
    print_line("-", 65)
    print(f"  {'Account':<13}  {'Name':<20}  {'Type':<10}  {'Expiry':<8}  Status")
    print_line("-", 65)

    for acc_num in cards:
        acc    = accounts[acc_num]
        card   = cards[acc_num]
        status = GREEN if card["status"] == "Active" else RED
        print(f"  {acc_num:<13}  {acc['full_name']:<20}  {card['card_type']:<10}  "
              f"{card['expiry']:<8}  {status}{card['status']}{RESET}")

    print_line("-", 65)
    print(f"\n  Total Cards : {len(cards)}")
    wait_enter()

def admin_view_all_fds():
    """View all fixed deposits"""
    clear_screen()
    print_header("ALL FIXED DEPOSITS — BANK OF BALOCHISTAN")

    total_fds = count_all_fds()
    if total_fds == 0:
        print_warning("No fixed deposits found.")
        wait_enter()
        return

    total_fd_amount = 0.0
    print()
    print_line("-", 65)

    for acc_num in fixed_deposits:
        acc = accounts[acc_num]
        for fd_id in fixed_deposits[acc_num]:
            fd              = fixed_deposits[acc_num][fd_id]
            total_fd_amount = total_fd_amount + fd["amount"]
            status          = GREEN if fd["status"] == "Active" else BLUE
            print(f"  {BOLD}{acc['full_name']} ({acc_num}){RESET}")
            print(f"  FD ID     :  {CYAN}{fd['fd_id']}{RESET}")
            print(f"  Amount    :  PKR {fd['amount']:,.2f}")
            print(f"  Maturity  :  {GREEN}PKR {fd['maturity_amount']:,.2f}{RESET}  on  {fd['maturity_date']}")
            print(f"  Status    :  {status}{fd['status']}{RESET}")
            print_line("-", 65)

    print(f"\n  Total FDs          : {total_fds}")
    print(f"  Total FD Amount    : PKR {total_fd_amount:,.2f}")
    wait_enter()

def admin_bank_summary():
    """Complete bank summary report"""
    clear_screen()
    print_header("BANK SUMMARY REPORT — BANK OF BALOCHISTAN")
    print()
    print(f"  {BOLD}Generated by   :{RESET}  {ADMIN_NAME}")
    print(f"  {BOLD}Generated at   :{RESET}  {get_datetime()}")
    print()
    print_line("-", 65)
    print(f"  {BOLD}ACCOUNT STATISTICS{RESET}")
    print_line("-", 65)
    print(f"  Total Accounts     :  {len(accounts)}")
    print(f"  Active Accounts    :  {GREEN}{count_active_accounts()}{RESET}")
    print(f"  Blocked Accounts   :  {RED}{count_blocked_accounts()}{RESET}")

    frozen_count = 0
    closed_count = 0
    for acc_num in accounts:
        if accounts[acc_num]["status"] == "Frozen":
            frozen_count = frozen_count + 1
        if accounts[acc_num]["status"] == "Closed":
            closed_count = closed_count + 1

    print(f"  Frozen Accounts    :  {YELLOW}{frozen_count}{RESET}")
    print(f"  Closed Accounts    :  {closed_count}")
    print()
    print_line("-", 65)
    print(f"  {BOLD}FINANCIAL SUMMARY{RESET}")
    print_line("-", 65)
    print(f"  Total Bank Balance :  {GREEN}PKR {get_total_bank_balance():,.2f}{RESET}")
    print(f"  Total Loan Amount  :  {RED}PKR {get_total_active_loans():,.2f}{RESET}")
    print(f"  Total Transactions :  {count_all_transactions()}")
    print(f"  Total Cards Issued :  {count_all_cards()}")
    print(f"  Total Loans        :  {count_all_loans()}")
    print(f"  Active Loans       :  {count_active_loans()}")
    print(f"  Total Fixed Deps   :  {count_all_fds()}")
    print()
    print_line("-", 65)
    print(f"  {BOLD}ACCOUNT TYPE BREAKDOWN{RESET}")
    print_line("-", 65)

    savings_count  = 0
    current_count  = 0
    salary_count   = 0
    student_count  = 0
    business_count = 0

    for acc_num in accounts:
        atype = accounts[acc_num]["account_type"]
        if atype == "Savings":
            savings_count  = savings_count + 1
        elif atype == "Current":
            current_count  = current_count + 1
        elif atype == "Salary":
            salary_count   = salary_count + 1
        elif atype == "Student":
            student_count  = student_count + 1
        elif atype == "Business":
            business_count = business_count + 1

    print(f"  Savings Accounts   :  {savings_count}")
    print(f"  Current Accounts   :  {current_count}")
    print(f"  Salary Accounts    :  {salary_count}")
    print(f"  Student Accounts   :  {student_count}")
    print(f"  Business Accounts  :  {business_count}")
    print()
    print_line("=", 65)
    wait_enter()

def admin_add_sample_data():
    """Add sample accounts for testing"""
    clear_screen()
    print_header("ADD SAMPLE TEST ACCOUNTS")
    print()
    print(f"  {CYAN}This will add 5 sample accounts for testing purposes.{RESET}")
    print()

    confirm = input("  Proceed? (yes/no) : ").strip().lower()
    if confirm != "yes":
        print_warning("Cancelled.")
        wait_enter()
        return

    sample_data = {
        1: {
            "full_name"    : "Ahmad Baloch",
            "father_name"  : "Ali Baloch",
            "mother_name"  : "Fatima Baloch",
            "date_of_birth": "10-05-1990",
            "gender"       : "M",
            "cnic"         : "5410011111110",
            "phone"        : "03001111111",
            "email"        : "ahmad@test.com",
            "address"      : "Sariab Road",
            "city"         : "Quetta",
            "occupation"   : "Engineer",
            "account_type" : "Savings",
            "currency"     : "PKR",
            "balance"      : 50000.0,
            "pin"          : "1111"
        },
        2: {
            "full_name"    : "Sara Mengal",
            "father_name"  : "Hasan Mengal",
            "mother_name"  : "Zara Mengal",
            "date_of_birth": "22-08-1995",
            "gender"       : "F",
            "cnic"         : "5410022222220",
            "phone"        : "03002222222",
            "email"        : "sara@test.com",
            "address"      : "Airport Road",
            "city"         : "Quetta",
            "occupation"   : "Doctor",
            "account_type" : "Current",
            "currency"     : "PKR",
            "balance"      : 120000.0,
            "pin"          : "2222"
        },
        3: {
            "full_name"    : "Karim Raisani",
            "father_name"  : "Usman Raisani",
            "mother_name"  : "Noor Raisani",
            "date_of_birth": "05-12-1988",
            "gender"       : "M",
            "cnic"         : "5410033333330",
            "phone"        : "03003333333",
            "email"        : "karim@test.com",
            "address"      : "Jinnah Road",
            "city"         : "Quetta",
            "occupation"   : "Teacher",
            "account_type" : "Salary",
            "currency"     : "PKR",
            "balance"      : 75000.0,
            "pin"          : "3333"
        },
        4: {
            "full_name"    : "Zainab Bugti",
            "father_name"  : "Nawab Bugti",
            "mother_name"  : "Haleema Bugti",
            "date_of_birth": "14-03-2000",
            "gender"       : "F",
            "cnic"         : "5410044444440",
            "phone"        : "03004444444",
            "email"        : "zainab@test.com",
            "address"      : "Samungli Road",
            "city"         : "Quetta",
            "occupation"   : "Student",
            "account_type" : "Student",
            "currency"     : "PKR",
            "balance"      : 25000.0,
            "pin"          : "4444"
        },
        5: {
            "full_name"    : "Dawood Marri",
            "father_name"  : "Ghulam Marri",
            "mother_name"  : "Bilqees Marri",
            "date_of_birth": "30-09-1982",
            "gender"       : "M",
            "cnic"         : "5410055555550",
            "phone"        : "03005555555",
            "email"        : "dawood@test.com",
            "address"      : "Commercial Area",
            "city"         : "Turbat",
            "occupation"   : "Businessman",
            "account_type" : "Business",
            "currency"     : "PKR",
            "balance"      : 300000.0,
            "pin"          : "5555"
        }
    }

    loading("Creating sample accounts")

    for key in sample_data:
        data    = sample_data[key]
        acc_num = generate_account_number()

        accounts[acc_num] = {
            "account_number" : acc_num,
            "full_name"      : data["full_name"],
            "father_name"    : data["father_name"],
            "mother_name"    : data["mother_name"],
            "date_of_birth"  : data["date_of_birth"],
            "gender"         : data["gender"],
            "cnic"           : data["cnic"],
            "phone"          : data["phone"],
            "alt_phone"      : "Not Provided",
            "email"          : data["email"],
            "address"        : data["address"],
            "city"           : data["city"],
            "occupation"     : data["occupation"],
            "account_type"   : data["account_type"],
            "currency"       : data["currency"],
            "balance"        : data["balance"],
            "pin"            : data["pin"],
            "status"         : "Active",
            "created_date"   : get_date(),
            "created_time"   : get_time(),
            "wrong_attempts" : 0,
            "last_login"     : "Never"
        }

        transactions[acc_num]  = {}
        beneficiaries[acc_num] = {}
        notifications[acc_num] = {}

        record_transaction(
            acc_num, "Account Opening",
            data["balance"], data["balance"],
            "Initial deposit on account opening"
        )

        add_notification(acc_num, f"Welcome to {BANK_NAME}! Account created successfully.")

        print(f"  {GREEN}✔{RESET}  {data['full_name']:<22}  Acc: {CYAN}{acc_num}{RESET}  PIN: {YELLOW}{data['pin']}{RESET}")

    print()
    print_success("5 sample accounts added successfully!")
    print(f"  {YELLOW}Use the above account numbers and PINs to login as customer.{RESET}")
    wait_enter()

def admin_delete_account():
    """Permanently delete an account"""
    clear_screen()
    print_header("DELETE ACCOUNT")
    print()

    acc_num = input("  Enter Account Number : ").strip()
    if acc_num not in accounts:
        print_error("Account not found!")
        wait_enter()
        return

    acc = accounts[acc_num]
    print(f"\n  Account  :  {acc['full_name']}")
    print(f"  Balance  :  {acc['currency']} {acc['balance']:,.2f}")
    print()
    print(f"  {RED}{BOLD}⚠  WARNING: This will permanently delete the account!{RESET}")
    print(f"  {RED}  All transactions, loans and cards will also be removed.{RESET}")
    print()

    confirm_text = input("  Type  DELETE  to confirm : ").strip()
    if confirm_text == "DELETE":
        del accounts[acc_num]

        if acc_num in transactions:
            del transactions[acc_num]
        if acc_num in loans:
            del loans[acc_num]
        if acc_num in cards:
            del cards[acc_num]
        if acc_num in fixed_deposits:
            del fixed_deposits[acc_num]
        if acc_num in beneficiaries:
            del beneficiaries[acc_num]
        if acc_num in notifications:
            del notifications[acc_num]
        if acc_num in cheque_books:
            del cheque_books[acc_num]

        print_success(f"Account {acc_num} permanently deleted.")
    else:
        print_warning("Deletion cancelled.")
    wait_enter()

def admin_send_notification():
    """Send notification to an account"""
    clear_screen()
    print_header("SEND NOTIFICATION")
    print()

    acc_num = input("  Enter Account Number : ").strip()
    if acc_num not in accounts:
        print_error("Account not found!")
        wait_enter()
        return

    acc = accounts[acc_num]
    print(f"  Account : {acc['full_name']} ({acc_num})")
    print()

    message = input("  Enter message to send : ").strip()
    if message == "":
        print_error("Message cannot be empty.")
        wait_enter()
        return

    add_notification(acc_num, f"[Admin Message] {message}")
    print_success("Notification sent successfully!")
    wait_enter()

def admin_view_profile():
    """View admin profile"""
    clear_screen()
    print_header("ADMIN PROFILE")
    print()
    print_line("-", 65)
    print(f"  {BOLD}Admin Name     :{RESET}  {ADMIN_NAME}")
    print(f"  {BOLD}Username       :{RESET}  {ADMIN_USERNAME}")
    print(f"  {BOLD}CNIC           :{RESET}  {ADMIN_CNIC}")
    print(f"  {BOLD}Role           :{RESET}  Bank Manager / Administrator")
    print(f"  {BOLD}Bank           :{RESET}  {BANK_NAME}")
    print(f"  {BOLD}Branch         :{RESET}  Head Office, {BANK_ADDRESS}")
    print(f"  {BOLD}Phone          :{RESET}  {BANK_PHONE}")
    print(f"  {BOLD}Email          :{RESET}  {BANK_EMAIL}")
    print(f"  {BOLD}Session Time   :{RESET}  {get_datetime()}")
    print()
    print_line("-", 65)
    print(f"\n  {BOLD}SYSTEM STATISTICS (Live):{RESET}")
    print_line("-", 65)
    print(f"  Total Accounts  :  {len(accounts)}")
    print(f"  Active Accounts :  {count_active_accounts()}")
    print(f"  Total Loans     :  {count_all_loans()}")
    print(f"  Active Loans    :  {count_active_loans()}")
    print(f"  Total Cards     :  {count_all_cards()}")
    print(f"  Total FDs       :  {count_all_fds()}")
    print(f"  Total TXNs      :  {count_all_transactions()}")
    print(f"  Bank Balance    :  {GREEN}PKR {get_total_bank_balance():,.2f}{RESET}")
    print_line("=", 65)
    wait_enter()

# ================================================================
#                     EXIT SCREEN
# ================================================================

def show_exit_screen():
    """Goodbye screen"""
    clear_screen()
    print(BOLD + CYAN)
    print_line("=", 65)
    print()
    print(f"{'Thank You for Banking with Us!':^65}")
    print()
    print(f"{BANK_NAME:^65}")
    print(f"{BANK_SLOGAN:^65}")
    print()
    print(f"{'Phone: ' + BANK_PHONE:^65}")
    print(f"{'Email: ' + BANK_EMAIL:^65}")
    print()
    print_line("=", 65)
    print(RESET)
    slow_print("  Goodbye! Have a wonderful day! 🌟", 0.04)
    print(f"\n  {get_datetime()}")
    print()
    time.sleep(1)

# ================================================================
#                     MAIN PROGRAM
# ================================================================

def main():
    """Entry point — starts the Bank of Balochistan system"""
    show_welcome_screen()

    while True:
        choice = show_main_menu()

        if choice == "1":
            acc_num = customer_login()
            if acc_num is not None:
                customer_dashboard(acc_num)

        elif choice == "2":
            open_new_account()

        elif choice == "3":
            admin_login()

        elif choice == "4":
            show_about_bank()

        elif choice == "5":
            show_exit_screen()
            sys.exit(0)

        else:
            print_error("Invalid choice! Please enter 1, 2, 3, 4, or 5.")
            wait_enter()

# ================================================================
#                     RUN THE PROGRAM
# ================================================================

if __name__ == "__main__":
    main()
    