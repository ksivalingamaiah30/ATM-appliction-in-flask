from flask import Flask,render_template,request,url_for,redirect
import mysql.connector
app=Flask(__name__)
accounts={}
mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="siva@301",
    database="siva"
)
@app.route('/')
def Home():
    return render_template('index.html')
@app.route('/create', methods=['POST'])
def create_account():
    acc_no=request.form['acc_no']
    name=request.form['name']
    balance=int(request.form['balance'])
   
    accounts[acc_no]={"name":name,"balance":balance,}
    return redirect(url_for('dashboard', acc_no=acc_no))
@app.route('/dashboard/<acc_no>')
def dashboard(acc_no):
    data=accounts[acc_no]
    return render_template('dashboard.html', acc_no=acc_no, data=data)
@app.route('/deposit/<acc_no>',methods=['POST'])
def Depopsit(acc_no):
    amount=int(request.form['amount'])
    accounts[acc_no]['balance']+=amount
    return redirect(url_for('dashboard', acc_no=acc_no))
@app.route('/withdraw/<acc_no>',methods=['POST'])
def Withdraw(acc_no):
    amount=int(request.form['amount'])
    accounts[acc_no]['balance']-=amount
    return redirect(url_for('dashboard', acc_no=acc_no))
@app.route('/delete/<acc_no>',methods=['POST'])
def delete_account(acc_no):
    del accounts[acc_no]
    return redirect(url_for('Home'))


if __name__=='__main__':
    app.run(debug=True)