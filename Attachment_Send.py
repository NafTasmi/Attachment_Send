import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication

def send_email_with_attachment():
    # Email configuration
    sender_email = "nafisatasmiya@gmail.com"  # Replace with your Gmail
    receiver_email = "mashihoor@gmail.com"
    password = "ilrh rtxm wpvm qwsf"  # Gmail App Password
    
    # File to attach (change this to your file path)
    file_path = "D:\CyberSecurity Certificates\Introduction to Bash-course.pdf"  # or "document.pdf", "image.jpg", etc.
    
    # Create message
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = "Email with File Attachment"
    
    # Email body
    test = "This is an attachment"
    body = f"""
    Hello!
    
    Here is the demo text you requested:
    "{test}"
    
    I've also attached the requested file.
    
    Best regards,
    Nafisa Tasmiya
    """
    
    message.attach(MIMEText(body, "plain"))
    
    # Attach file
    try:
        with open(file_path, "rb") as file:
            part = MIMEApplication(file.read(), Name=os.path.basename(file_path))
        
        # Add header
        part['Content-Disposition'] = f'attachment; filename="{os.path.basename(file_path)}"'
        message.attach(part)
        print(f"✅ File '{file_path}' attached successfully!")
        
    except FileNotFoundError:
        print(f"❌ File '{file_path}' not found!")
        return
    except Exception as e:
        print(f"❌ Error attaching file: {e}")
        return
    
    # Send email
    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, message.as_string())
        print("✅ Email with attachment sent successfully!")
    except Exception as e:
        print(f"❌ Error sending email: {e}")

# Run the function
send_email_with_attachment()