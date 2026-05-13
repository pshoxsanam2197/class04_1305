# 7-m
class BankCard:
    bank_name = "Anor Bank"
    currency = "UZS"

    def __init__(self,owner, balance, card_number, password):
        self.owner = owner
        self.balance = balance
        self.card_number = card_number
        self.password = password

    def show_card(self):
        print(f"Mulk egasi: {self.owner}")
        print(f"Pul miqdori {self.balance}")
        print(f"Karta raqam {self.card_number}")
        print(f"Parol {self.password}")
