import csv
import json
from datetime import date


# =========================================================
# SECTION A - TRAVEL PACKAGE MANAGEMENT
# =========================================================

def add_package(packages):
    package_id = input("Enter Package ID: ")

    for p in packages:
        if p["id"] == package_id:
            print("Package ID already exists!")
            return

    destination = input("Enter Destination: ")
    duration = int(input("Enter Duration in days: "))
    price = float(input("Enter Price: "))
    seats = int(input("Enter Available Seats: "))

    if duration <= 0 or price <= 0 or seats < 0:
        print("Invalid details!")
        return

    package = {
        "id": package_id,
        "destination": destination,
        "duration": duration,
        "price": price,
        "seats": seats
    }

    packages.append(package)
    print("Package added successfully!")


def display_packages(packages):
    if len(packages) == 0:
        print("No packages available.")
        return

    for p in packages:
        print("\nPackage ID:", p["id"])
        print("Destination:", p["destination"])
        print("Duration:", p["duration"], "days")
        print("Price:", p["price"])
        print("Available Seats:", p["seats"])


def search_package(packages):
    key = input("Enter Package ID or Destination: ").lower()
    found = False

    for p in packages:
        if key == p["id"].lower() or key in p["destination"].lower():
            print(p)
            found = True

    if not found:
        print("Package not found!")


def update_package(packages):
    package_id = input("Enter Package ID to update: ")

    for p in packages:
        if p["id"] == package_id:
            print("1. Update Destination")
            print("2. Update Duration")
            print("3. Update Price")
            print("4. Update Available Seats")

            choice = input("Enter choice: ")

            if choice == "1":
                p["destination"] = input("New Destination: ")

            elif choice == "2":
                value = int(input("New Duration: "))
                if value <= 0:
                    print("Invalid duration!")
                    return
                p["duration"] = value

            elif choice == "3":
                value = float(input("New Price: "))
                if value <= 0:
                    print("Invalid price!")
                    return
                p["price"] = value

            elif choice == "4":
                value = int(input("New Seats: "))
                if value < 0:
                    print("Invalid seats!")
                    return
                p["seats"] = value

            else:
                print("Invalid choice!")
                return

            print("Package updated successfully!")
            return

    print("Package not found!")


def filter_budget(packages):
    budget = float(input("Enter your budget: "))
    found = False

    for p in packages:
        if p["price"] <= budget:
            print(p)
            found = True

    if not found:
        print("No packages within your budget.")


def limited_availability(packages):
    print("Packages with limited availability:")
    found = False

    for p in packages:
        if 0 < p["seats"] <= 5:
            print(p)
            found = True

    if not found:
        print("No packages with limited availability.")


# =========================================================
# SECTION B - BOOKING MANAGEMENT
# =========================================================

def register_customer(customers):
    customer_id = input("Enter Customer ID: ")

    for c in customers:
        if c["id"] == customer_id:
            print("Customer already exists!")
            return

    name = input("Enter Customer Name: ")
    contact = input("Enter Contact Number: ")

    customer = {
        "id": customer_id,
        "name": name,
        "contact": contact
    }

    customers.append(customer)
    print("Customer registered successfully!")


def create_booking(packages, customers, bookings, payments):
    customer_id = input("Enter Customer ID: ")
    package_id = input("Enter Package ID: ")

    customer_exists = False
    selected_package = None

    # Check customer
    for c in customers:
        if c["id"] == customer_id:
            customer_exists = True

    # Find package
    for p in packages:
        if p["id"] == package_id:
            selected_package = p

    if not customer_exists:
        print("Customer not found!")
        return

    if selected_package is None:
        print("Package not found!")
        return

    travellers = int(input("Enter Number of Travellers: "))

    if travellers <= 0:
        print("Invalid number of travellers!")
        return

    if travellers > selected_package["seats"]:
        print("Not enough seats available!")
        return

    booking_id = input("Enter Booking ID: ")

    for b in bookings:
        if b["booking_id"] == booking_id:
            print("Booking ID already exists!")
            return

    total_cost = selected_package["price"] * travellers
    print("Total Booking Cost: Rs.", total_cost)

    confirm = input("Confirm Booking? (yes/no): ").lower()

    if confirm != "yes":
        print("Booking not confirmed.")
        return

    booking = {
        "booking_id": booking_id,
        "customer_id": customer_id,
        "package_id": package_id,
        "destination": selected_package["destination"],
        "travellers": travellers,
        "total_cost": total_cost,
        "status": "Confirmed",
        "date": str(date.today())
    }

    payment = {
        "booking_id": booking_id,
        "amount": total_cost,
        "status": "Paid"
    }

    bookings.append(booking)
    payments.append(payment)

    selected_package["seats"] -= travellers

    print("Booking successful!")
    print("Payment recorded!")
    print("Remaining Seats:", selected_package["seats"])
    print("Booked Package Details:", selected_package)


def cancel_booking(packages, bookings, payments):
    booking_id = input("Enter Booking ID to cancel: ")

    for b in bookings:
        if b["booking_id"] == booking_id:

            if b["status"] == "Cancelled":
                print("Booking already cancelled!")
                return

            for p in packages:
                if p["id"] == b["package_id"]:
                    p["seats"] += b["travellers"]

            b["status"] = "Cancelled"

            for payment in payments:
                if payment["booking_id"] == booking_id:
                    payment["status"] = "Refunded"

            print("Booking cancelled successfully!")
            return

    print("Booking not found!")


def display_bookings(bookings):
    if len(bookings) == 0:
        print("No bookings available.")
        return

    for b in bookings:
        print("\nBooking ID:", b["booking_id"])
        print("Customer ID:", b["customer_id"])
        print("Package ID:", b["package_id"])
        print("Destination:", b["destination"])
        print("Travellers:", b["travellers"])
        print("Total Cost:", b["total_cost"])
        print("Status:", b["status"])
        print("Date:", b["date"])


# =========================================================
# SECTION C - TOURISM ANALYTICS
# These functions use the LIST of bookings from Section B.
# =========================================================

def popular_destinations(bookings):
    destinations = {}

    for booking in bookings:
        if booking["status"] == "Confirmed":
            place = booking["destination"]
            travellers = booking["travellers"]

            if place in destinations:
                destinations[place] += travellers
            else:
                destinations[place] = travellers

    ranking = sorted(
        destinations.items(),
        key=lambda x: x[1],
        reverse=True
    )

    print("\nTop 3 Popular Destinations")

    for place, count in ranking[:3]:
        print(place, "-", count, "travellers")


def total_revenue(bookings, payments):
    revenue = 0

    for booking in bookings:
        if booking["status"] == "Confirmed":

            for payment in payments:
                if (payment["booking_id"] == booking["booking_id"]
                        and payment["status"] == "Paid"):

                    revenue += payment["amount"]

    print("Total Booking Revenue: Rs.", revenue)
    return revenue


def highest_revenue_package(packages, bookings, payments):
    package_revenue = {}

    for booking in bookings:
        if booking["status"] == "Confirmed":

            for payment in payments:
                if (payment["booking_id"] == booking["booking_id"]
                        and payment["status"] == "Paid"):

                    package_id = booking["package_id"]
                    amount = payment["amount"]

                    if package_id in package_revenue:
                        package_revenue[package_id] += amount
                    else:
                        package_revenue[package_id] = amount

    if len(package_revenue) == 0:
        print("No bookings available")
        return

    highest = max(package_revenue, key=package_revenue.get)

    for p in packages:
        if p["id"] == highest:
            print("Highest Revenue Package:", p["destination"])

    print("Package ID:", highest)
    print("Revenue: Rs.", package_revenue[highest])


def average_booking_value(bookings, payments):
    total = 0
    count = 0

    for booking in bookings:
        if booking["status"] == "Confirmed":

            for payment in payments:
                if (payment["booking_id"] == booking["booking_id"]
                        and payment["status"] == "Paid"):
                    total += booking["total_cost"]
                    count += 1

    if count == 0:
        print("No bookings available")
    else:
        average = total / count
        print("Average Booking Value: Rs.", round(average, 2))


def destination_statistics(bookings):
    statistics = {}

    for booking in bookings:
        if booking["status"] == "Confirmed":
            destination = booking["destination"]

            if destination not in statistics:
                statistics[destination] = {
                    "bookings": 0,
                    "travellers": 0,
                    "revenue": 0
                }

            statistics[destination]["bookings"] += 1
            statistics[destination]["travellers"] += booking["travellers"]
            statistics[destination]["revenue"] += booking["total_cost"]

    print("\nDestination-wise Statistics")

    for destination, details in statistics.items():
        print("\nDestination:", destination)
        print("Bookings:", details["bookings"])
        print("Travellers:", details["travellers"])
        print("Revenue: Rs.", details["revenue"])


def frequent_customers(customers, bookings):
    customer_count = {}

    for booking in bookings:
        if booking["status"] == "Confirmed":
            customer_id = booking["customer_id"]

            if customer_id in customer_count:
                customer_count[customer_id] += 1
            else:
                customer_count[customer_id] = 1

    print("\nFrequently Travelling Customers")
    found = False

    for customer_id, count in customer_count.items():
       
        if count >= 2:
            for customer in customers:
                if customer["id"] == customer_id:
                    print(customer["name"], "-", count, "bookings")
                    found = True

    if not found:
        print("No frequent customers found")


# =========================================================
# SECTION D - REPORTS AND DATA MANAGEMENT
# =========================================================

def save_packages(packages):
    with open("packages.csv", "w", newline="") as f:
        writer = csv.writer(f)

        writer.writerow([
            "Package ID", "Destination", "Duration",
            "Price", "Available Seats"
        ])

        for p in packages:
            writer.writerow([
                p["id"],
                p["destination"],
                p["duration"],
                p["price"],
                p["seats"]
            ])

    print("Packages saved in CSV!")


def save_bookings(bookings):
    with open("bookings.json", "w") as f:
        json.dump(bookings, f, indent=4)

    print("Bookings saved in JSON!")


def save_payments(payments):
    with open("payments.json", "w") as f:
        json.dump(payments, f, indent=4)

    print("Payment records saved!")


def save_customers(customers):
    with open("customers.json", "w") as f:
        json.dump(customers, f, indent=4)

    print("Customer records saved!")


def load_packages():
    packages = []

    try:
        with open("packages.csv", "r", newline="") as f:
            reader = csv.DictReader(f)

            for row in reader:
                packages.append({
                    "id": row["Package ID"],
                    "destination": row["Destination"],
                    "duration": int(row["Duration"]),
                    "price": float(row["Price"]),
                    "seats": int(row["Available Seats"])
                })

    except FileNotFoundError:
        print("No previous package records found.")

    return packages


def load_json(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def load_all_data():
    packages = load_packages()
    customers = load_json("customers.json")
    bookings = load_json("bookings.json")
    payments = load_json("payments.json")

    return packages, customers, bookings, payments


def save_all_data(packages, customers, bookings, payments):
    save_packages(packages)
    save_customers(customers)
    save_bookings(bookings)
    save_payments(payments)


def monthly_report(bookings, payments):
    month = input("Enter month (YYYY-MM): ")

    count = 0
    revenue = 0

    for booking in bookings:
        if (booking["date"].startswith(month)
                and booking["status"] == "Confirmed"):

            for payment in payments:
                if (payment["booking_id"] == booking["booking_id"]
                        and payment["status"] == "Paid"):
                    count += 1
                    revenue += booking["total_cost"]

    print("\nMONTHLY REPORT")
    print("Total Bookings =", count)
    print("Total Revenue =", revenue)


# =========================================================
# MAIN MENU - RUN THE COMPLETE TRAVELEASE PROGRAM
# =========================================================

def main():
    packages, customers, bookings, payments = load_all_data()

    while True:
        print("\n========== TRAVELEASE ==========")
        print("1. Travel Package Management")
        print("2. Booking Management")
        print("3. Tourism Analytics")
        print("4. Reports and Data Management")
        print("5. Save All Data")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            while True:
                print("\n--- PACKAGE MANAGEMENT ---")
                print("1. Add Package")
                print("2. Display Packages")
                print("3. Search Package")
                print("4. Update Package")
                print("5. Filter by Budget")
                print("6. Limited Availability")
                print("0. Back")

                option = input("Enter choice: ")

                if option == "1":
                    add_package(packages)
                elif option == "2":
                    display_packages(packages)
                elif option == "3":
                    search_package(packages)
                elif option == "4":
                    update_package(packages)
                elif option == "5":
                    filter_budget(packages)
                elif option == "6":
                    limited_availability(packages)
                elif option == "0":
                    break
                else:
                    print("Invalid choice!")

        elif choice == "2":
            while True:
                print("\n--- BOOKING MANAGEMENT ---")
                print("1. Register Customer")
                print("2. Create Booking")
                print("3. Display Bookings")
                print("4. Cancel Booking")
                print("0. Back")

                option = input("Enter choice: ")

                if option == "1":
                    register_customer(customers)
                elif option == "2":
                    create_booking(packages, customers, bookings, payments)
                elif option == "3":
                    display_bookings(bookings)
                elif option == "4":
                    cancel_booking(packages, bookings, payments)
                elif option == "0":
                    break
                else:
                    print("Invalid choice!")

        elif choice == "3":
            while True:
                print("\n--- TOURISM ANALYTICS ---")
                print("1. Top 3 Popular Destinations")
                print("2. Total Booking Revenue")
                print("3. Highest Revenue Package")
                print("4. Average Booking Value")
                print("5. Destination-wise Statistics")
                print("6. Frequently Travelling Customers")
                print("0. Back")

                option = input("Enter choice: ")

                if option == "1":
                    popular_destinations(bookings)
                elif option == "2":
                    total_revenue(bookings,payments)
                elif option == "3":
                    highest_revenue_package(packages, bookings, payments)
                elif option == "4":
                    average_booking_value(bookings, payments)
                elif option == "5":
                    destination_statistics(bookings)
                elif option == "6":
                    frequent_customers(customers, bookings)
                elif option == "0":
                    break
                else:
                    print("Invalid choice!")

        elif choice == "4":
            while True:
                print("\n--- REPORTS AND DATA MANAGEMENT ---")
                print("1. Save Packages in CSV")
                print("2. Save Bookings in JSON")
                print("3. Save Payment Records")
                print("4. Load Previous Booking Records")
                print("5. Monthly Booking and Revenue Report")
                print("0. Back")

                option = input("Enter choice: ")

                if option == "1":
                    save_packages(packages)
                elif option == "2":
                    save_bookings(bookings)
                elif option == "3":
                    save_payments(payments)
                elif option == "4":
                    packages, customers, bookings, payments = load_all_data()
                    print("Previous records loaded.")
                elif option == "5":
                    monthly_report(bookings, payments)
                elif option == "0":
                    break
                else:
                    print("Invalid choice!")

        elif choice == "5":
            save_all_data(packages, customers, bookings, payments)

        elif choice == "0":
            save_all_data(packages, customers, bookings, payments)
            print("Thank you for using TravelEase!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
