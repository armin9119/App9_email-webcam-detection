import email
from email.mime.multipart import MIMEMultipart
from email.message import EmailMessage
import smtplib
import imghdr
password = 'udfw itvm zahp wdfg'
email_s = 'armincook7@gmail.com'
receiver_email = 'armin91198452@gmail.com'

def send_email(image_path):
    print('Sending email')
    msg = MIMEMultipart()
    email_massage = EmailMessage()
    email_massage['Subject'] = 'New customer showed up'
    email_massage.set_content('Hey, we just saw new customer!')

    with open(image_path, 'rb') as file:
        content = file.read()

    email_massage.add_attachment(content, maintype='image',
                                 subtype=imghdr.what(None ,content))

    gmail = smtplib.SMTP('smtp.gmail.com', 587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(email_s, password)
    gmail.sendmail(email_s, receiver_email, email_massage.as_string())
    gmail.quit()
    print('Email sent')

if __name__ == '__main__':
    send_email('images/150.png')

