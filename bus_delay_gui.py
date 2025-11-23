import numpy as np
import tkinter as tk
from tkinter import messagebox

RISK_WEIGHTS = np.array([2, 3, 4])
DELAY_THRESHOLD = 5

ROUTE_BASE_DELAY = {
    "101": 0,
    "202": 1,
    "303": 2,
}

def mock_get_live_features(route_number):
    is_peak_time = 1 if np.random.rand() > 0.3 else 0
    is_bad_weather = 1 if np.random.rand() > 0.8 else 0
    is_high_traffic = 1 if np.random.rand() > 0.6 else 0
    return np.array([is_peak_time, is_bad_weather, is_high_traffic])

def predict_delay(route_name):
    if route_name not in ROUTE_BASE_DELAY:
        return None, None, None, None
    live_features = mock_get_live_features(route_name)
    risk_score = np.dot(live_features, RISK_WEIGHTS) + ROUTE_BASE_DELAY[route_name]
    return live_features, ROUTE_BASE_DELAY[route_name], risk_score, risk_score >= DELAY_THRESHOLD

def on_predict():
    route_name = route_entry.get().strip()
    features, base_delay, risk_score, is_delayed = predict_delay(route_name)
    if features is None:
        messagebox.showerror("Error", f"Route '{route_name}' not recognized. Please choose from 101, 202, 303.")
        result_label.config(text="")
        features_label.config(text="")
    else:
        features_str = (f"Peak Time: {features[0]}, Bad Weather: {features[1]}, High Traffic: {features[2]}\n"
                        f"Base Delay Score: {base_delay}\nCalculated Total Risk Score: {risk_score}")
        features_label.config(text=features_str)
        if is_delayed:
            result_label.config(text=f"🚨 Route {route_name} is LIKELY DELAYED (Score ≥ {DELAY_THRESHOLD})", fg="red")
        else:
            result_label.config(text=f"✅ Route {route_name} is EXPECTED TO BE ON TIME (Score < {DELAY_THRESHOLD})", fg="green")

# GUI setup
root = tk.Tk()
root.title("🚍 Bus Delay Prediction System")

tk.Label(root, text="Enter Bus Route Number (e.g., 101, 202, 303):").pack(pady=10)
route_entry = tk.Entry(root)
route_entry.pack(pady=5)

predict_btn = tk.Button(root, text="Predict Delay", command=on_predict)
predict_btn.pack(pady=10)

features_label = tk.Label(root, text="", justify=tk.LEFT, font=("Arial", 10))
features_label.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack(pady=10)

root.mainloop()
