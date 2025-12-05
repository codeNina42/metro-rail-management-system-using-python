import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk  # pip install pillow

# --------------------------
# Metro Rail Management Logic
# --------------------------

class Ticket:
    ticket_counter = 1

    def __init__(self, passenger_name, train, start, end, fare):
        self.id = Ticket.ticket_counter
        Ticket.ticket_counter += 1

        self.passenger_name = passenger_name
        self.train = train
        self.start = start
        self.end = end
        self.fare = fare

    def __str__(self):
        return f"{self.passenger_name} - {self.train} ({self.start} → {self.end}) | {self.fare} BDT"


class MetroSystem:
    def __init__(self):
        self.tickets = []

    def book_ticket(self, passenger_name, train, start, end, fare):
        ticket = Ticket(passenger_name, train, start, end, fare)
        self.tickets.append(ticket)
        return ticket


# --------------------------
# GUI
# --------------------------

class MetroGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Metro Rail Management System")
        self.root.geometry("900x500")
        self.root.configure(bg="black")

        # ----------------- Background Image -----------------
        self.bg_image = Image.open("metro.jpg")  # Your background image
        self.bg_image = self.bg_image.resize((900, 500), Image.Resampling.LANCZOS)
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)
        self.bg_label = tk.Label(self.root, image=self.bg_photo)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        # ----------------- Style -----------------
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TLabel", background="black", foreground="white", font=("Segoe UI", 11))
        style.configure("TEntry", fieldbackground="#2a2a2a", foreground="white", font=("Segoe UI", 11))
        style.map("TButton", background=[("active", "#505050")])
        style.configure("Treeview", background="#2a2a2a", foreground="white", rowheight=28, fieldbackground="#2a2a2a")
        style.configure("Treeview.Heading", background="#444", foreground="white")

        self.system = MetroSystem()

        # ----------------- Title -----------------
        title = ttk.Label(root, text="🚇 Metro Rail Management System", font=("Segoe UI", 18, "bold"))
        title.pack(pady=15)

        # ----------------- Form -----------------
        form_frame = tk.Frame(root, bg="#1e1e1e")
        form_frame.pack(pady=10)

        self.create_label_entry(form_frame, "Passenger Name:", 0)
        self.create_label_entry(form_frame, "Train Name:", 1)
        self.create_label_entry(form_frame, "Start Station:", 2)
        self.create_label_entry(form_frame, "End Station:", 3)

        ttk.Label(form_frame, text="Fare (BDT):").grid(row=4, column=0, sticky="w", padx=5, pady=5)
        self.fare_entry = ttk.Entry(form_frame, width=30)
        self.fare_entry.grid(row=4, column=1, pady=5)

        book_btn = ttk.Button(root, text="Book Ticket", command=self.book_ticket)
        book_btn.pack(pady=10)

        # ----------------- Ticket List -----------------
        self.ticket_list = ttk.Treeview(root, columns=("Passenger", "Train", "Start", "End", "Fare"), show="headings", height=10)
        for col in ("Passenger", "Train", "Start", "End", "Fare"):
            self.ticket_list.heading(col, text=col)
            self.ticket_list.column(col, width=150)

        self.ticket_list.pack(pady=10)

    # ----------------- Helper -----------------
    def create_label_entry(self, frame, text, row):
        ttk.Label(frame, text=text).grid(row=row, column=0, sticky="w", padx=5, pady=5)
        entry = ttk.Entry(frame, width=30)
        entry.grid(row=row, column=1, pady=5)
        setattr(self, text.replace(" ", "_").replace(":", "").lower() + "_entry", entry)

    # ----------------- Book Ticket -----------------
    def book_ticket(self):
        passenger = self.passenger_name_entry.get()
        train = self.train_name_entry.get()
        start = self.start_station_entry.get()
        end = self.end_station_entry.get()
        fare = self.fare_entry.get()

        if not (passenger and train and start and end and fare):
            messagebox.showerror("Error", "Fill all fields!")
            return

        ticket = self.system.book_ticket(passenger, train, start, end, fare)

        self.ticket_list.insert("", "end", values=(ticket.passenger_name, ticket.train, ticket.start, ticket.end, ticket.fare))
        messagebox.showinfo("Success", f"Ticket booked for {ticket.passenger_name}!")


# --------------------------
# Run Application
# --------------------------

root = tk.Tk()
MetroGUI(root)
root.mainloop()
