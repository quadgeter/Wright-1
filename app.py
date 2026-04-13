from flask import Flask, request, render_template, send_from_directory
import os

app = Flask(__name__)



SMTP_EMAIL = 'wright1contractors.noreply@gmail.com'
SMTP_PASSWORD = 'davb dipy chpu ynua'
OWNER_EMAIL = 'wright1contractors@gmail.com'


@app.route("/", methods=['GET', 'POST'])
def home():
    if request.method == "POST":
        cust_name = request.form.get('name')
        cust_email = request.form.get('email')
        cust_phone = request.form.get('phone_number')
        message = request.form.get('comment')

        import smtplib
        from email.mime.text import MIMEText
        from email.mime.multipart import MIMEMultipart

        # --- Email 1: Notification to business owner ---
        owner_text = (
            f"============\n"
            f"Customer Lead Generated From https://wright1contractors.com/\n"
            f"==============\n"
            f"Customer Name: {cust_name}\n"
            f"Customer Email: {cust_email}\n"
            f"Customer Phone: {cust_phone}\n"
            f"Service Message: {message}\n"
            f"=========="
        )

        owner_msg = MIMEMultipart()
        owner_msg['Subject'] = "New Customer Lead"
        owner_msg['From'] = SMTP_EMAIL
        owner_msg['To'] = OWNER_EMAIL
        owner_msg.attach(MIMEText(owner_text))

        # --- Email 2: Confirmation to customer ---
        customer_text = (
            f"Hi {cust_name},\n\n"
            f"Thank you for reaching out to Wright 1 Lawncare & Contracting! "
            f"We have received your message and will get back to you as soon as possible.\n\n"
            f"Here is a summary of your inquiry:\n"
            f"  Phone: {cust_phone}\n"
            f"  Message: {message}\n\n"
            f"If you need immediate assistance, feel free to call us directly.\n\n"
            f"Best regards,\n"
            f"Wright 1 Lawncare & Contracting\n"
            f"wright1contractors@gmail.com"
        )

        customer_msg = MIMEMultipart()
        customer_msg['Subject'] = "Wright 1 Contractors - We Received Your Message!"
        customer_msg['From'] = SMTP_EMAIL
        customer_msg['To'] = cust_email
        customer_msg.attach(MIMEText(customer_text))

        try:
            s = smtplib.SMTP('smtp.gmail.com', 587)
            s.ehlo()
            s.starttls()
            s.login(SMTP_EMAIL, SMTP_PASSWORD)

            s.sendmail(SMTP_EMAIL, OWNER_EMAIL, owner_msg.as_string())
            s.sendmail(SMTP_EMAIL, cust_email, customer_msg.as_string())

            s.quit()
        except Exception as e:
            print(f"Email sending failed: {e}")

    return render_template("index.html")

@app.route('/favicon.ico')
def favicon():
    return send_from_directory(os.path.join(app.root_path, 'static'),
        'favicon.ico',mimetype='image/vnd.microsoft.icon')
    

if __name__ == "__main__": 
    app.run(debug=True)
