# Created By Zachary Mangiafesto 
# pip install scipy numpy --trusted-host pypi.org --trusted-host files.pythonhosted.org

import tkinter as tk
from tkinter import messagebox
import numpy as np
import scipy.special as sp

# BER Parameter Thresholds
BER_THRESHOLD_LOW = 0.000000
BER_THRESHOLD_HIGH = 0.000010

# BER Calculation Function
def calculate_ber():
    try:
        snr_db = float(snr_entry.get())  # Get SNR input
        snr_linear = 10**(snr_db / 10)  # Convert to linear scale
        ber = 0.5 * sp.erfc(np.sqrt(snr_linear / 2))  # Compute BER
        
        # Determine Pass/Fail
        result_status = "PASS" if BER_THRESHOLD_LOW <= ber <= BER_THRESHOLD_HIGH else "FAIL"
        result_color = "green" if result_status == "PASS" else "red"

        # Log result to file
        with open("ber_results.log", "a") as log_file:
            log_file.write(f"SNR (dB): {snr_db}, BER: {ber:.6f}, Status: {result_status}\n")

        # Update GUI with result and color
        result_label.config(text=f"BER: {ber:.6f} ({result_status})", fg=result_color)

    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number.")

# Create the main window
root = tk.Tk()
root.title("BER Calculator")
root.geometry("350x250")

# Label and Input Field
tk.Label(root, text="Enter SNR (dB):").pack(pady=5)
snr_entry = tk.Entry(root)
snr_entry.pack(pady=5)

# Compute Button
compute_btn = tk.Button(root, text="Calculate BER", command=calculate_ber)
compute_btn.pack(pady=10)

# Result Label
result_label = tk.Label(root, text="BER: N/A", font=("Arial", 12))
result_label.pack(pady=10)

# Run the Application
root.mainloop()
