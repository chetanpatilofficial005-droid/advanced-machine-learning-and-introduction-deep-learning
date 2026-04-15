import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import tkinter as tk
from tkinter import messagebox

# ================= ML MODEL ================= #

# Load dataset
data = pd.read_csv(r"C:\Users\admin\Desktop\my-project\global_food_security_intelligence.csv")

# Select features
features = [
    'agricultural_land_pct',
    'cereal_yield_kg_per_ha',
    'gdp_per_capita_usd',
    'population_total',
    'undernourishment_pct'
]

X = data[features]
y = data['food_crisis_flag']

# Handle missing values
X = X.fillna(X.mean())
y = y.fillna(0)

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# ================= GUI ================= #

def predict():
    try:
        # Get values from input fields
        agri = float(entry_agri.get())
        cereal = float(entry_cereal.get())
        gdp = float(entry_gdp.get())
        pop = float(entry_pop.get())
        under = float(entry_under.get())

        # Create DataFrame
        input_data = pd.DataFrame([{
            'agricultural_land_pct': agri,
            'cereal_yield_kg_per_ha': cereal,
            'gdp_per_capita_usd': gdp,
            'population_total': pop,
            'undernourishment_pct': under
        }])

        # Predict
        result = model.predict(input_data)[0]

        if result == 1:
            output_label.config(text="⚠️ Food Crisis Likely", fg="red")
        else:
            output_label.config(text="✅ No Food Crisis", fg="green")

    except:
        messagebox.showerror("Error", "Please enter valid numbers")

# Create window
root = tk.Tk()
root.title("Food Security Prediction")
root.geometry("400x400")

# Labels & Inputs
tk.Label(root, text="Agricultural Land %").pack()
entry_agri = tk.Entry(root)
entry_agri.pack()

tk.Label(root, text="Cereal Yield (kg/ha)").pack()
entry_cereal = tk.Entry(root)
entry_cereal.pack()

tk.Label(root, text="GDP per Capita").pack()
entry_gdp = tk.Entry(root)
entry_gdp.pack()

tk.Label(root, text="Population").pack()
entry_pop = tk.Entry(root)
entry_pop.pack()

tk.Label(root, text="Undernourishment %").pack()
entry_under = tk.Entry(root)
entry_under.pack()

# Predict Button
tk.Button(root, text="Predict", command=predict, bg="blue", fg="white").pack(pady=10)

# Output
output_label = tk.Label(root, text="", font=("Arial", 14))
output_label.pack()

# Run app
root.mainloop()