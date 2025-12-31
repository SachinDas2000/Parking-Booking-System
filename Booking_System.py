import random
import datetime
class BookingSystem:
    def __init__(self):
        self.parking_places={}
        self.booking={}
    def add_parking(self,place,capacity,price_per_hour):
        self.parking_places[place]={
            "capacity":capacity,
            "price_per_hour":price_per_hour,
            "available_slots": capacity
            }
    def start_booking(self,place,vehicle_number,duration_hours):
        if place not in self.parking_places:
            return "There is no parking places are available for this location"
        elif self.parking_places[place]["available_slots"]==0:
            return "Parking slots are full"
        payment=input("Confirm payment(yes/no):")
        if payment.lower()=="yes":
            total_price=self.parking_places[place]["price_per_hour"]*duration_hours
            otp=""
            for i in range(0,4):
                otp+=str(random.randint(0,9))
            print("Total bill :RS.",total_price)
            print("Your one time password for the payment is ",otp)
            user_otp=input("Please enter the 4-digit OTP shown on your screen to complete the payment :")
            if user_otp==otp:
                self.parking_places[place]["available_slots"]-=1
                self.booking[vehicle_number]={
                    "place":place,
                    "start_time":datetime.datetime.now(),
                    "paid_amount":total_price,
                    "booked_hours":duration_hours
                    }
                return "Booking successful for vehicle ",vehicle_number
            else:
                return "Incorrect otp . Try again later."
        else:
            return "Payment denied."
    def releasing_vehicle(self,vehicle_number):
        if vehicle_number not in self.booking:
            return "No booking found for this vehicle ."
        else:
            booking=self.booking[vehicle_number]
            place=booking["place"]
            end_time=datetime.datetime.now()
            parked_duration=(end_time-booking["start_time"]).total_seconds()/3600
            booked_hours=booking["booked_hours"]
            self.parking_places[place]["available_slots"]+=1
            del self.booking[vehicle_number]
            if parked_duration<=booked_hours:
                return "Vehicle released successfully. Thank you!"
            else:
                extra_hours=round(parked_duration-booked_hours,2)
                extra_charge=extra_hours*self.parking_places[place]["price_per_hour"]
                return "Extra parking of ",extra_hours," hours. Pay Rs.",extra_charge
    def display(self):
        return self.parking_places
    
    
obj=BookingSystem()
obj.add_parking("Ameerpet",100,50)
obj.add_parking("Begumpet",50,30)
obj.add_parking("Bulgumpet",110,50)
obj.add_parking("SRNagar",80,60)
obj.add_parking("HussainSagar",60,50)
obj.add_parking("Lakdikapool",200,50)
print(obj.start_booking("Ameerpet","OD29K2000",5))
print(obj.releasing_vehicle("OD29K2000"))
# print(obj.display())
        
    
        
        
        