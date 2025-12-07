import tkinter as tk

def convert_currency():

    amount_egp = entry_amount.get()
    
    amount_egp_float = float(amount_egp)
    
    rate = 47.4863 

    amount_usd = amount_egp_float / rate
    
    result_label.config(text=f"القيمة بالدولار: ${round(amount_usd, 2)}")

root = tk.Tk()
root.title("برنامج تحويل العملات")
root.geometry("400x300") 
root.config(bg="#f0f0f0") 


header_label = tk.Label(root, text="محول الجنيه المصري إلى دولار", font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#333")
header_label.pack(pady=20)

instruction_label = tk.Label(root, text="أدخل المبلغ بالجنيه المصري:", font=("Arial", 12), bg="#f0f0f0")
instruction_label.pack()

entry_amount = tk.Entry(root, font=("Arial", 14), width=20)
entry_amount.pack(pady=10)

convert_btn = tk.Button(root, text="تحويل الآن", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", command=convert_currency)
convert_btn.pack(pady=10)

result_label = tk.Label(root, text="القيمة بالدولار: ---", font=("Arial", 14, "bold"), bg="#f0f0f0", fg="blue")
result_label.pack(pady=20)

root.mainloop()