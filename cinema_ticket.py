class cinema_Hall:

    def __init__(self, name, number_of_tickets, ):
        self.name = name
        self.number_of_tickets = number_of_tickets
        self.seat_available = 5

    def  book_ticket(self):
        if self.seat_available >= self.number_of_tickets :
            self.seat_available -= self.number_of_tickets
            print(self.name, "booked", self.number_of_tickets, "ticket(s).")
            print("Now", self.seat_available, "seat(s) are available.")

        else:
            print(" we're sorry😌, the is no remaining seat. ")   

    def cancel_ticket(self, tickets_to_cancel):
        if tickets_to_cancel > 0 and tickets_to_cancel <= (5-self.seat_available):
            self.seat_available += tickets_to_cancel
            print(tickets_to_cancel, "ticket(s) cancelled successfully.")
            print("Now", self.seat_available, "seat(s) are available.")

        else:
            print(" oops🤭, here is no ticket to cancel.")   

# a = input("Enter your good name: ")
# b = int(input("enter the number of tickets you want to book "))

costumer_1 = cinema_Hall("harry", 4)
costumer_1.book_ticket()         
costumer_1.cancel_ticket(2)