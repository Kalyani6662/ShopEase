import smtplib
from email.message import EmailMessage
def send_mail(to,subject,body):
    try:
        obj=smtplib.SMTP_SSL('smtp.gmail.com',465)
        obj.login('kalyanikondapalli0@gmail.com','decn ljsj plfi efau')
        msg=EmailMessage()
        msg['FROM']='kalyanikondapalli0@gmail.com'
        msg['SUBJECT']=subject
        msg['TO']=to
        msg.set_content(body)
        obj.send_message(msg)
        print('Email sent')
    except Exception as e:
        print('Could not send email',str(e))