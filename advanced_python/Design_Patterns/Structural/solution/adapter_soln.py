# class BankSDK:
#     # The OLD version of the bank SDK had a method called make_payment()
#     def make_payment(self, amount_in_paise, currency):
#         print(f"Bank: charged {amount_in_paise} paise ({currency})")

class BankSDK:
    # The bank released a new version: make_payment() was renamed to charge()
    def charge(self, amount_in_paise, currency):
        print(f"Bank: charged {amount_in_paise} paise ({currency})")


class BankAdapter:
    def __init__(self, sdk):
        self.sdk = sdk

    def pay(self,rupees):
        self.sdk.charge(int(rupees * 100), "INR")


bank = BankAdapter(BankSDK())


# checkout page
def checkout_page(rupees):
    bank.pay(rupees)


# subscription page
def subscription_page(rupees):
    bank.pay(rupees)


for page in (checkout_page, subscription_page):
    try:
        page(499)
    except AttributeError as e:
        print(f"{page.__name__} crashed: {e}")

# Every page calls the SDK directly, so every page breaks and needs a fix.