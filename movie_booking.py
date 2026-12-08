import mysql.connector

# ---------- DATABASE CONNECTION ----------

def connect_db():

    return mysql.connector.connect(
        host="localhost",
        user="movie_user",
        password="MovieProject2026!",
        database="movie_db"
    )

# ---------- BOOK MOVIE TICKET ----------

def book_ticket():

    conn = connect_db()
    cur = conn.cursor()

    bid = int(input("Enter Booking ID: "))
    name = input("Enter Customer Name: ")
    movie = input("Enter Movie Name: ")
    time = input("Enter Show Time: ")
    seats = int(input("Enter Number of Seats: "))
    price = float(input("Enter Price per Ticket: "))

    total = seats * price

    query = """INSERT INTO bookings VALUES
     (%s,%s,%s,%s,%s,%s,%s)"""

    cur.execute(query,
    (bid, name, movie, time, seats, price, total))

    conn.commit()

    print("Ticket booked successfully!")
    print("Total Amount:", total)

    conn.close()

# ---------- VIEW ALL BOOKINGS ----------

def view_bookings():

    conn = connect_db()
    cur = conn.cursor()

    cur.execute("SELECT * FROM bookings")
    data = cur.fetchall()

    print("\nID | NAME | MOVIE | TIME | SEATS | PRICE | TOTAL")
    print("-"*60)

    for row in data:
        print(row)

    conn.close()

# ---------- SEARCH BOOKING ----------

def search_booking():

    conn = connect_db()
    cur = conn.cursor()

    bid = int(input("Enter Booking ID to search: "))

    cur.execute(
        "SELECT * FROM bookings WHERE booking_id=%s",
        (bid,)
    )

    data = cur.fetchone()

    if data:
        print("Booking Found:", data)
    else:
        print("Booking not found")

    conn.close()

# ---------- UPDATE BOOKING ----------

def update_booking():

    conn = connect_db()
    cur = conn.cursor()

    bid = int(input("Enter Booking ID to update: "))
    seats = int(input("Enter New Number of Seats: "))

    cur.execute(
        "SELECT ticket_price FROM bookings WHERE booking_id=%s",
        (bid,)
    )

    data = cur.fetchone()

    if data:
        price = data[0]
        total = seats * price

        cur.execute(
            """UPDATE bookings
            SET seats=%s, total_amount=%s
            WHERE booking_id=%s""",
            (seats, total, bid)
        )

        conn.commit()
        print("Booking updated successfully!")
    else:
        print("Booking not found")

    conn.close()

# ---------- CANCEL BOOKING ----------

def cancel_booking():

    conn = connect_db()
    cur = conn.cursor()

    bid = int(input("Enter Booking ID to cancel: "))

    cur.execute(
        "DELETE FROM bookings WHERE booking_id=%s",
        (bid,)
    )

    conn.commit()

    if cur.rowcount > 0:
        print("Booking cancelled successfully!")
    else:
        print("Booking not found")

    conn.close()

# ---------- MAIN MENU ----------

def main():

    while True:

        print("\n--- MOVIE TICKET BOOKING SYSTEM ---")
        print("1. Book Movie Ticket")
        print("2. View All Bookings")
        print("3. Search Booking")
        print("4. Update Booking")
        print("5. Cancel Booking")
        print("6. Exit")

        ch = int(input("Enter choice: "))

        if ch == 1:
            book_ticket()

        elif ch == 2:
            view_bookings()

        elif ch == 3:
            search_booking()

        elif ch == 4:
            update_booking()

        elif ch == 5:
            cancel_booking()

        elif ch == 6:
            print("Thank you for using Movie Ticket Booking System!")
            break

        else:
            print("Invalid choice")

main()
