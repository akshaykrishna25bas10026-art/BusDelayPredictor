 Bus Delay Prediction System

This project is a simple rule-based public bus delay prediction system, implemented in Python with a graphical user interface (GUI) using Tkinter and NumPy. It allows users to select a route, simulate real-time risk factors, and instantly predicts whether a bus is likely to be delayed.

## Features

- **Predicts delays** for three routes: 101, 202, and 303
- **Simulates real-time factors** (Peak Time, Bad Weather, High Traffic)
- **Rule-based engine** with configurable weights and thresholds
- **Easy-to-use GUI** for input and output
- **No scikit-learn or external ML dependencies**

## Technologies Used

- Python 3
- Tkinter (built-in Python GUI library)
- NumPy

## Installation

1. Clone or download the repository.
2. Ensure you have Python 3 installed.
3. Install dependencies (if needed):
    ```
    pip install numpy
    ```
4. Run the main Python file:
    ```
    python bus_delay_gui.py
    ```

## Usage

1. Launch the GUI application.
2. Enter a bus route number (choose from **101, 202, 303**).
3. Click "Predict Delay".
4. The app will display simulated risk factors and predict whether the bus is likely delayed or on time.


## Project Structure

bus_delay_predictor/
├── bus_delay_gui.py
├── README.md 
├── statement.md
├── PROJECT REPORT.pdf


## Customization

- To add more routes or adjust risk weightings, edit the `ROUTE_BASE_DELAY` and `RISK_WEIGHTS` variables in the Python script.
- The prediction logic is fully rule-based and can be expanded for more features.


## Author

   Akshaykrishna 
   25BAS10026


