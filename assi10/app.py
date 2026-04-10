from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = "secret_key_123" 

USER = {"username": "admin", "password": "123"}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    if username == USER['username'] and password == USER['password']:
        otp = str(random.randint(1000, 9999))
        session['otp'] = otp
        return f"Success|{otp}" # Sending a flag and the code
    return "Error|Invalid Credentials"

@app.route('/verify', methods=['POST'])
def verify():
    user_otp = request.form.get('otp')
    if user_otp == session.get('otp'):
        session.pop('otp', None)
        return "Login Successful! ✅"
    return "Wrong OTP ❌"

if __name__ == '__main__':
    app.run(debug=True)