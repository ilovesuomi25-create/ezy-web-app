import os
from flask import Flask, jsonify

# This tells Flask: "Look for HTML files right in the exact same folder I am in!"
app = Flask(__name__, template_folder=".")




# 1. THE HOMEPAGE ROUTE
@app.route("/")
def home():
    myvar = """
<!DOCTYPE html>
        <html>
        <head>
        <title>bom.res</title>
        <style>
            body { background-color: #222; color: white; font-family: verdana; }
            div { background-color: orange; padding: 15px; }
            a { color: white; text-decoration: none; font-weight: bold; }
        </style>
        </head>
        <body>
        <div>
            <h1>Ezy: Who We Are</h1>
            <a href="/about_us">Click here to go to About Us</a>
        </div>
        </body>
        </html>
"""
    return myvar  

# 2. THE ABOUT US ROUTE
@app.route("/about_us")
def func():
   mybom = """
<!DOCTYPE html>
<html>
<head>
    <title>bom.res</title>
    <style>
        body { background-color: #222; }
        div { background-color: orange; padding: 15px; }
        h1 { color: white; font-family: verdana; font-weight: lighter; font-size: 40px; margin: 0 0 10px 0; }
        p { color: white; font-family: verdana; font-weight: lighter; margin: 5px 0; }
        p:hover { color: orangered; font-style: italic; }
        a { text-decoration: none; }
    </style>
</head>
<body>

    <div>
        <h1>Ezy: About Us</h1>
        <a href="/support">
            <p>Support Us</p>
        </a>
        <a href="/"> <p>Go Back Home</p>
        </a>
    </div>
    <p>The team is the full stack developer 'boomboocat' and the copilot is Google Gemini.</p>
    <p>Basic static and Full Stack web applictations are built.</p>
    <p>Salary: £0.00 (Let's change this!)</p>
</body>
</html>
"""
   return mybom

# 3. THE SUPPORT ROUTE (This runs when you visit /support)
@app.route("/support")
def fun():
    myshling = """
<!DOCTYPE html>
<html>
<head>
    <title>bom.res</title>
    <script src="https://js.stripe.com/v3/"></script>
    <style>
        body { background-color: #222; }
        div { background-color: orange; padding: 15px; }
        h1 { color: white; font-family: verdana; font-weight: lighter; font-size: 40px; margin: 0 0 10px 0; }
        p { color: white; font-family: verdana; font-weight: lighter; margin: 5px 0; }
        p:hover { color: orangered; font-style: italic; }
        a { text-decoration: none; }
        button { background-color: green; color: white; padding: 10px; border-radius: 20px; font-weight: bold; cursor: pointer; }
        /* Container where Stripe's overlay will magically appear */
        #checkout-overlay { margin-top: 20px; }
    </style>
</head>
<body>

    <div>
    <h1>Ezy: Support Us</h1>
        <a href="/"> <p>Go Back Home</p>
        </a>
    </div>
    <br>
    <a href="https://polar.sh/checkout/polar_c_sYgm4c5RH7TAhEWgr0oAlq5PhacxW1Sj1oviv0CAV5B">
       <button id="pay-btn">Pay To Support Us</button>
    </a>
</body>
</html>
"""
    return myshling


# 4. NEW ROUTE: Securely generates the checkout request
# THE CORRECT COMPLIANT SYNTAX


# 5. NEW ROUTE: The success landing page
@app.route("/success")
def success():
    ding = """
<body style="background-color: #222; color: white; font-family: verdana; text-align: center; padding-top: 50px;">
        <h1>🎉 Thank you for the support! 🎉</h1>
        <p>boomboocat's salary is no longer £0.00.</p>
        <a href="/" style="color: orange;">Go Back Home</a>
    </body>
"""
    return ding


# RUN THE SERVER Explicitly on port 5001 to avoid 'Address already in use' errors
# Make sure there are NO spaces at the beginning of this line!
if __name__ == "__main__":
    print("🚀 BOOTING UP FLASK SERVER...")
    app.run(host="0.0.0.0", port=5001, debug=True)