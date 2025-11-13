from email import header
from flask import Blueprint, render_template, request, redirect, url_for , session,flash
import pymysql

from Member import get_connection
from config import *

con = pymysql.connect(host=HOST, user=USER, password=PASS, database=DATABASE)
user = Blueprint('user', __name__)


@user.route('/loginpage')
def Loginpage():
    if "username" not in session:
        return render_template('login/login.html',headername='Login System')
    else:
        return redirect(url_for('member.Showdatamember'))

@user.route('/checklogin', methods=['POST'])
def Checklogin():
    username = request.form['username']
    password = request.form['password']
    con = get_connection()
    cur = con.cursor()
    sql = 'SELECT * FROM tb_user WHERE usr_username = %s AND usr_password = %s AND usr_status = 1'
    cur.execute(sql,(username, password))
    rows = cur.fetchall()
    print('Number of rows in data encounter = ' + str(len(rows)))
    cur.close()
    con.close()
    if len(rows) > 0:
        session['username'] = username

        session['fname'] = rows[0][1]
        session['lname'] = rows[0][2]
        session.permanent = True
        print(session)
        return redirect(url_for('member.Showdatamember'))
    else:
        flash('Login Failed')
        return render_template('login.html',headername='Login System')

@user.route('/logoff')
def Logoff():
    session.clear()
    print(session)
    return redirect(url_for('user.Loginpage'))




@user.route('/regisuser')
def Register():
    return render_template('adduser.html',headername='Register')



@user.route('/adduser', methods=['POST'])
def Adduser():
    if request.method == 'POST':
        fname = request.form['fname']
        lname = request.form['lname']
        username = request.form['username']
        password = request.form['password']
        repassword = request.form['repassword']

        if password != repassword:
            flash('Passwords do not match')
            return render_template('adduser.html',headername='Register')
        con = get_connection()
        cur = con.cursor()
        sql = "insert into tb_user (usr_fname,usr_lname,usr_username,usr_password) values (%s,%s,%s,%s)"
        cur.execute(sql, (fname, lname, username, password))
        con.commit()
        cur.close()
        con.close()
        flash('successfully added waiting dev check')
        return render_template('login.html',headername='Register',status = "waiting")








