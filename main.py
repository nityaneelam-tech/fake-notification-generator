import random
import time
import tkinter as tk
from tkinter import messagebox
import datetime

# For sound (Windows only)
try:
    import winsound
    sound_available = True
except:
    sound_available = False

# Categories
notifications = {
    "Social": [
        "Someone liked your post ❤️",
        "New friend request 🤝",
        "You have a new message 💬"
    ],
    "Shopping": [
        "Your order has been shipped 📦",
        "Flash sale starts now 🔥",
        "Price dropped on your wishlist item 💸"
    ],
    "Banking": [
        "Low balance alert 💰",
        "Transaction successful ✅",
        "Suspicious login detected ⚠️"
    ]
}

# Save history to file
def save_to_file(text):
    with open("notification_history.txt", "a") as file:
        file.write(text + "\n")

# Generate notification
def generate_notification():
    category = selected_category.get()

    if category == "All":
        all_msgs = sum(notifications.values(), [])
        message = random.choice(all_msgs)
    else:
        message = random.choice(notifications[category])

    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    final_msg = f"[{timestamp}] {message}"

    # Show popup
    messagebox.showinfo("🔔 Notification", final_msg)

    # Play sound (if available)
    if sound_available:
        winsound.Beep(1000, 300)

    # Save history
    save_to_file(final_msg)

# Generate multiple notifications
def start_notifications():
    count = int(entry_count.get())

    for i in range(count):
        root.after(i * 2000, generate_notification)

# GUI Setup
root = tk.Tk()
root.title("Fake Notification Generator")
root.geometry("350x250")

# Title
label_title = tk.Label(root, text="🔔 Notification Generator", font=("Arial", 14))
label_title.pack(pady=10)

# Category selection
selected_category = tk.StringVar(value="All")
tk.Label(root, text="Select Category:").pack()

options = ["All", "Social", "Shopping", "Banking"]
menu = tk.OptionMenu(root, selected_category, *options)
menu.pack()

# Number of notifications
tk.Label(root, text="Number of Notifications:").pack()
entry_count = tk.Entry(root)
entry_count.pack()
entry_count.insert(0, "3")

# Button
btn = tk.Button(root, text="Start", command=start_notifications)
btn.pack(pady=15)

# Run GUI
root.mainloop()