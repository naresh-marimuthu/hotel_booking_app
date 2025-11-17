import pandas as pd

class FrontEnd:
    def __init__(self):
        self.df = pd.read_csv("resources/hotels.csv", dtype=str)

    def view(self):
        print(self.df)


class Hotel:
    def __init__(self, hotel_id):
        self.hotel_id = hotel_id
        self.df_hotel = pd.read_csv("resources/hotels.csv", dtype=str)

    def book(self):
        self.df_hotel.loc[self.df_hotel["id"] == self.hotel_id, "available"] = "no"
        print("Ticket booked successfull!")
    
    def available(self):
        is_available = self.df_hotel.loc[self.df_hotel["id"] == self.hotel_id, "available"].squeeze()
        print(f"is_available: {is_available}")
        if is_available:
            return True
        else:
            return False


class Payment:
    def __init__(self, number):
        self.number = number
        self.df_cards = pd.read_csv("resources/cards.csv", dtype=str)

    def validate(self, expiration, cvc, holder):
        ticket = {"number" : self.number, "expiration": expiration, "cvc": cvc, "holder": holder}
        cards = self.df_cards.to_dict(orient="records")
        if ticket in cards:
            return True
        else:
            return False
        

class DigitalPayment(Payment):
    def __init__(self, number):
        self.number = number
        self.df_security = pd.read_csv("resources/card_security.csv", dtype=str)

    def security(self, password):
        retrived_password = self.df_security.loc[self.df_security["number"] == self.number, "password"]
        print(f"retrived_password : {retrived_password}")

        if retrived_password.empty:
            return False
        return retrived_password.iloc[0] == password 


class Ticket:
    def __init__(self, name, hotel_id):
        self.name = name
        self.hotel_id = hotel_id

    def confirmation(self):
        result = f"Thank you for booking! Please find the details: Name: {self.name} and Hotel: {self.hotel_id}"
        return result


if __name__ == "__main__":
    front_end = FrontEnd()
    front_end.view()

    hotel_id = input("Enter the hotel id: ")
    cust_name = input("Enter customer name: ")

    hotel = Hotel(hotel_id = hotel_id)
    
    if hotel.available():
        card_number = input("Enter Card Number :")
        card_number = str(card_number)
        payment = Payment(number=card_number)
        if payment.validate(expiration="12/26", cvc="123", holder="JOHN SMITH"):
            passcode = input("Enter passcode: ")
            digital = DigitalPayment(number=card_number)
            if digital.security(password=passcode):
                hotel.book()
                ticket = Ticket(name=cust_name, hotel_id=hotel_id)
                print(ticket.confirmation())

            else:
                print("Invalid passkey")
        else:
            print("Issue with Payment")
    else:
        print("Hotel is not available.")
