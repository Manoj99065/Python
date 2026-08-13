# # # from twilio.rest import Client
# # # import random

# # # # Twilio credentials (replace with your own)
# # # account_sid = 'your_account_sid'
# # # auth_token = 'your_auth_token'
# # # twilio_phone_number = 'your_twilio_phone_number'

# # # # User's mobile number (replace with the target mobile number)
# # # user_phone_number = 'target_mobile_number'

# # # # Generate a random 6-digit OTP
# # # otp = random.randint(100000, 999999)

# # # # Initialize the Twilio client
# # # client = Client(account_sid, auth_token)

# # # # Create the message
# # # message = client.messages.create(
# # #     body=f"Your OTP is {otp}",
# # #     from_=twilio_phone_number,
# # #     to=user_phone_number
# # # )

# # # print(f"Sent OTP {otp} to {user_phone_number}")
# # import smtplib
# # import random
# # import string

# # # Function to generate a random OTP
# # def generate_otp(length=6):
# #     return ''.join(random.choices(string.digits, k=length))

# # # Function to send OTP via email
# # def send_otp(receiver_email, otp):
# #     sender_email = "your-email@gmail.com"
# #     sender_password = "your-email-password"  # Use App Password if needed

# #     subject = "Your OTP Code"
# #     message = f"Your OTP for authentication is: {otp}"

# #     email_message = f"Subject: {subject}\n\n{message}"

# #     try:
# #         server = smtplib.SMTP("smtp.gmail.com", 587)
# #         server.starttls()
# #         server.login(sender_email, sender_password)
# #         server.sendmail(sender_email, receiver_email, email_message)
# #         server.quit()
# #         print("OTP sent successfully!")
# #     except Exception as e:
# #         print(f"Error sending email: {e}")

# # # Main function to generate and send OTP
# # def main():
# #     receiver_email = input("Enter recipient email: ")
# #     otp = generate_otp()
# #     send_otp(receiver_email, otp)
# #     print(f"Your OTP is: {otp}")  # For debugging; remove in production.

# # if __name__ == "__main__":
# #     main()



# from twilio.rest import Client
# import random

# # Twilio credentials (Replace with your actual credentials from Twilio console)
# ACCOUNT_SID = "your_twilio_account_sid"
# AUTH_TOKEN = "your_twilio_auth_token"
# TWILIO_PHONE_NUMBER = "+1234567890"  # Your Twilio phone number

# # Function to generate a 6-digit OTP
# def generate_otp(length=6):
#     return str(random.randint(100000, 999999))

# # Function to send OTP via SMS
# def send_otp(mobile_number, otp):
#     try:
#         client = Client(ACCOUNT_SID, AUTH_TOKEN)
        
#         message = client.messages.create(
#             body=f"Your OTP for authentication is: {otp}",
#             from_=TWILIO_PHONE_NUMBER,
#             to=mobile_number
#         )
        
#         print(f"✅ OTP sent successfully! Message SID: {message.sid}")
#     except Exception as e:
#         print(f"❌ Failed to send OTP. Error: {e}")

# # Main function to handle OTP process
# def main():
#     mobile_number = input("📞 Enter recipient mobile number (with country code): ")
#     otp = generate_otp()
#     send_otp(mobile_number, otp)
#     print(f"🔐 Your OTP is: {otp} (For testing, remove this in production)")

# if __name__ == "__main__":
#     main()


from twilio.rest import Client
import random

# Twilio Credentials (Replace with your actual credentials)
ACCOUNT_SID = "your_twilio_account_sid"  # Found in Twilio Console
AUTH_TOKEN = "your_twilio_auth_token"    # Found in Twilio Console
TWILIO_PHONE_NUMBER = "+1234567890"  # Your Twilio phone number

# Function to generate a random 6-digit OTP
def generate_otp(length=6):
    return str(random.randint(100000, 999999))

# Function to send OTP via SMS
def send_otp(mobile_number, otp):
    try:
        client = Client(ACCOUNT_SID, AUTH_TOKEN)
        
        message = client.messages.create(
            body=f"🔐 Your OTP for authentication is: {otp}",
            from_=TWILIO_PHONE_NUMBER,
            to=mobile_number
        )
        
        print(f"✅ OTP sent successfully to {mobile_number}!")
        print(f"Message SID: {message.sid}")  # Debugging Info
    except Exception as e:
        print(f"❌ Error sending OTP: {e}")

# Main function to generate and send OTP
def main():
    mobile_number = input("📞 Enter recipient mobile number (with country code): ")
    
    # Validate phone number format
    if not mobile_number.startswith("+"):
        print("❌ Error: Please enter the number with country code (e.g., +91XXXXXXXXXX).")
        return
    
    otp = generate_otp()
    send_otp(mobile_number, otp)
    
    print(f"🔐 Your OTP is: {otp} (For testing, remove this in production)")

if __name__ == "__main__":
    main()

