# Linear Regression with TensorFlow

This project implements a simple **Linear Regression model** using **TensorFlow**.  
We will predict a continuous value (not 0/1).
Example: predict y from x where the true relationship is:

y=3x+2+noise

## Files
- `main.py` — Main Python script to train and evaluate the model
- `requirements.txt` — Python dependencies
- `.gitignore` — Files/folders ignored by Git
- `README.md` — Project documentation

## Installation

**1. Clone the repository:**

```bash
git clone https://github.com/JavierRiv0826/AI_Linear-Regression-tf.git
```

**2. Create and activate a virtual environment:**

Windows (PowerShell)

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies:**
```bash
pip install -r requirements.txt
```
## Usage

Run the script:
```bash
python main.py
```
This will train the model and print the results.

**Notes**

Tested with TensorFlow 2.20 (see requirements.txt for exact version)

Make sure your Python version is 3.8 or above

You can modify main.py to experiment with different datasets

## 👤 Author
**Javier Rivera**  
GitHub: *JavierRiv0826*