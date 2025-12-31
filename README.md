# 🚗 Parking Booking System (Python)

## 📌 Overview
The **Parking Booking System** is a simple Python-based console application that simulates real-world parking slot booking. Users can book a parking slot for a specific location, make a mock payment using OTP verification, and release the vehicle later. If the vehicle is parked longer than the booked duration, extra charges are calculated.

This project is suitable for:
- Python beginners
- OOP practice
- Logic-based interview preparation
- Mini project demonstrations

---

## 🧠 Features
- Add multiple parking locations
- Track parking capacity and available slots
- Book parking slots with OTP-based payment simulation
- Calculate parking duration using date & time
- Charge extra fees for overtime parking
- Release vehicles and update availability

---

## 🛠️ Technologies Used
- **Python 3**
- `random` module (OTP generation)
- `datetime` module (time tracking)

---

## 📂 Project Structure
```
booking_system.py   # Main Python file
README.md           # Project documentation
```

---

## ⚙️ How It Works

### 1️⃣ Add Parking Locations
Each parking place has:
- Capacity
- Price per hour
- Available slots

```python
obj.add_parking("Ameerpet", 100, 50)
```

---

### 2️⃣ Start Booking
- Checks if parking location exists
- Checks slot availability
- Asks for payment confirmation
- Generates a 4-digit OTP
- Confirms booking after OTP verification

```python
obj.start_booking("Ameerpet", "OD29K2000", 5)
```

---

### 3️⃣ Release Vehicle
- Calculates parked duration
- Compares with booked hours
- Charges extra amount if exceeded
- Frees parking slot

```python
obj.releasing_vehicle("OD29K2000")
```

---

## 🧪 Sample Output
```
Confirm payment(yes/no): yes
Total bill : RS. 250
Your one time password for the payment is  4839
Please enter the 4-digit OTP shown on your screen to complete the payment : 4839
Booking successful for vehicle OD29K2000
Vehicle released successfully. Thank you!
```

---

## 🚀 How to Run
1. Make sure Python 3 is installed
2. Save the code as `booking_system.py`
3. Run the program:

```bash
python booking_system.py
```

---

## ⚠️ Limitations
- Uses `input()` inside methods (not ideal for production)
- OTP is printed on the console (for demo purposes only)
- No database or file storage
- Single-user simulation

---

## 🔮 Future Improvements
- Separate business logic from user input
- Add menu-driven interface
- Store bookings in a database
- Add unit tests
- Convert to REST API using Flask or FastAPI

---

## 👨‍💻 Author
**Sachin Das**  
Python & Backend Developer

---

## 📄 License
This project is for learning and demonstration purposes only.
