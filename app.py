from flask import *
import pymysql
import pymysql.cursors

#step 8-on add product function
import os

#create a flask app
app = Flask(__name__)

#configure the upload folder
app.config['UPLOAD_FOLDERS'] = 'static/images'


#create the route of the API /end point
@app.route("/api/signup",methods=['POST'])

#Create a function to handle singup process 
def signup():
    if request.method == "POST":
        username = request.form["username"]
        email = request.form['email']
        passwd = request.form['passwd']
        phone = request.form.get("phone")

        #connect to the database for data storege
        connection = pymysql.connect(host='localhost',user='root',password='',database='SokoGarden')

        #intert the data to the database
        #cursor-allow run sql queries in python
        cursor = connection.cursor()
        cursor.execute('insert into users (username,email,passwd,phone) values(%s,%s,%s,%s)', (username, email, passwd, phone))

        # cursor the save or commits the change to the database

        connection.commit()

        return jsonify({
            "success":"Thank you for jioning us"
        })
    

#Create function to handle signin

#step 1-defind the route
@app.route('/api/signin', methods = ['POST'])

#step 2-create a function
def signin():

    #extract POST data
        email=request.form['email']
        passwd=request.form['passwd']

        #step 4- connect to the Db
        connection = pymysql.connect(host='localhost', user='root', password='', database='SokoGarden')


        #create corsor to return results in a dictionary,initialize connection

        cursor = connection.cursor(pymysql.cursors.DictCursor)

        #step 6-sql querry to select from the user table email and password
        sql = "select * from users where email = %s and passwd = %s"

        #step 7-preparing data to be replace placeholders %s
        data = (email, passwd)


        #step 8- use the corsor tos excute the sql provided  to replace the placeholders

        cursor.execute (sql, data)

        #step 9-check how row are found
        count = cursor.rowcount

        #step 10- count if row are zero ,invailid crendenmtials-no user found
        if count == 0:
             return jsonify({
                  "massage" : 'login failed'
             })
        else:
             #else there is a user return a new massage to say login sucess all user details,fetchnone() to gete user login detain

             user = cursor.fetchone()

             #step 11 - return he login success with login detain

             return jsonify({
                  "massage" : 'login success',
                  'user' :user
             })
        


#add products fuction
#step 1-Defind the root
@app.route("/api/add_product", methods=['POST'])

#step 2-create a function the perform the act of adding products
def add_product():
     if request.method == "POST":
          
          #step 3-extract the data

          product_name = request.form['product_name']
          product_description = request.form['product_description']
          product_cost =request.form ['product_cost']

         # product_photo = request.form['product_photo']
         #extract the image data
          photo= request.files['product_photo']

          #step 9-gate the image file name
          filename = photo.filename

          #step 10-speciffy were the image will be save(in static folder)-image path
          photo_path = os.path.join(app.config['UPLOAD_FOLDERS'], filename)

          #save the image
          photo.save(photo_path)
        


          #step 4-connect to the database
          connection = pymysql.connect(host='localhost', user='root', password='', database='SokoGarden')

          #step 5-prepare and execute quarry to insert the data into the database
          cursor = connection.cursor()

          cursor.execute('INSERT INTO product_details(product_name, product_description, product_cost, product_photo) VALUES(%s, %s, %s, %s)',(product_name, product_description, product_cost, filename))
          
          #step 6-commit/save the changes
          connection.commit()

          #step 7-return the massage
          return jsonify({
               'success' : 'product successfuly'
          })


#Gete product function
#defind the route
@app.route("/api/get_products_details", methods=["GET"])


#step 2 create a fuction
def get_product_details():

     #connect to the database for direct dictcutionary for direct dictionary resuld
     connection = pymysql.connect(host='localhost', user='root', password='', database='SokoGarden')

     #creating the cursor object and fetch all data from the product details table
     cursor = connection.cursor(pymysql.cursors.DictCursor)
     cursor.execute('SELECT * FROM product_details')
     product_details = cursor.fetchall()

     #close the database connection
     connection.close()

     #return the fetched the product
     return product_details

    
#M-PESA stk PAYMENT 

# import datetime
# import base64
# import requests
# from requests.auth import HTTPBasicAuth

# #step 1-define the route
# @app.route('/api/mpesa_payment', methods=['POST'])
# def mpesa_payment():
#      if request.method == "POST":
#           amount = request.form['amount']
#           phone = request.form['phone']


#           #step 2-crendential from DARAJA API
#           consumer_key = "GTWADFxIpUfDoNikNGqq1C3023evM6UH"
#           consumer_secret ="amFbAoUByPV2rM5A" 

#           #Step 3-Acess token url
#           api_url = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"

#           #step 4-request access token
#           r = requests.get(api_url, auth=HTTPBasicAuth(consumer_key, consumer_secret))

#           data = r.json()
#           access_token = "Bearer" + "" + data['access_token']

#           #step 5-generate the time stamp for the transaction
#           timestamp = datetime.datetime.today().strftime("Y%m%d%H%M%S")
#           #20260311125610

#           #stap 6-THE PASS from Safaricom
#           passkey = "bfb279f9aa9dbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919"

#           #stap 7-business shot code
#           business_short_code = "174379"

#           #step 8-create the password
#           data = business_short_code + passkey +timestamp

#           #step 9-encode the password
#           encode = base64.b64encode(data.encode())

#           #Step 10-convant the encode passcode to a string
#           password = encode.decode('utf-8')
#           #this transforms the password to readeble text


#           #step 11-create payment payload 
#           payload = {
#                'business_short_code' : '172379',
#                'password' :"{}".format(password),
#                'transactionType' : "CustomerPayBillonline",
#                'amount' : amount,
#                'partyA' : phone,
#                'partyB' : '174379',
#                'PhoneNumber' : phone,
#                'accountReference' : "account",
#                'transactionDesc' : "account"
               
#           }


#           #stap 12-creante HTTP Headers
#           headers = {
#                "Authorization" : access_token,
#                "Content-type" : "application/json"
#           }

#           #stk push endpoint
#           url = "https://sandbox.safaricom.co.ke./mpesa/stkpush/v1/processrequest"

#           #send the request to the safaricom
#           Response = requests.post(url, json=payload, headers=headers)

#           #print the the respornd
#           print(Response.text)
          

#           return jsonify({
#                "massage" : "plase compilete the payment if your phone we daliver in a minute"
#           })
          

# Mpesa Payment Route/Endpoint 
import requests
import datetime
import base64
from requests.auth import HTTPBasicAuth

@app.route('/api/mpesa_payment', methods=['POST'])
def mpesa_payment():
    if request.method == 'POST':
        amount = request.form['amount']
        phone = request.form['phone']
        # GENERATING THE ACCESS TOKEN
        # create an account on safaricom daraja
        consumer_key = "GTWADFxIpUfDoNikNGqq1C3023evM6UH"
        consumer_secret = "amFbAoUByPV2rM5A"

        api_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"  # AUTH URL
        r = requests.get(api_URL, auth=HTTPBasicAuth(consumer_key, consumer_secret))

        data = r.json()
        access_token = "Bearer" + ' ' + data['access_token']

        #  GETTING THE PASSWORD
        timestamp = datetime.datetime.today().strftime('%Y%m%d%H%M%S')
        passkey = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
        business_short_code = "174379"
        data = business_short_code + passkey + timestamp
        encoded = base64.b64encode(data.encode())
        password = encoded.decode('utf-8')

        # BODY OR PAYLOAD
        payload = {
            "BusinessShortCode": "174379",
            "Password": "{}".format(password),
            "Timestamp": "{}".format(timestamp),
            "TransactionType": "CustomerPayBillOnline",
            "Amount":amount ,  # use 1 when testing
            "PartyA": phone,  # change to your number
            "PartyB": "174379",
            "PhoneNumber": phone,
            "CallBackURL": "https://modcom.co.ke/api/confirmation.php",
            "AccountReference": "account",
            "TransactionDesc": "account"
        }

        # POPULAING THE HTTP HEADER
        headers = {
            "Authorization": access_token,
            "Content-Type": "application/json"
        }

        url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"  # C2B URL

        response = requests.post(url, json=payload, headers=headers)
        print(response.text)
        return jsonify({"message": "Please Complete Payment in Your Phone and we will deliver in minutes"})












#Run the app
if __name__=='__main__':
    app.run(debug=True)

