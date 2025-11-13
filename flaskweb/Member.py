import os

from flask import Blueprint, render_template, request, redirect, url_for , session
import pymysql
from config import *
import os



member = Blueprint('member', __name__)

def get_connection():
    return pymysql.connect(host=HOST, user=USER, password=PASS, database=DATABASE)

@member.route('/showmember')
def Showdatamember():
    if "username" not in session:
        return render_template('login.html',headername='Login System')

    con = get_connection()
    cur = con.cursor()
    sql = 'SELECT * FROM tb_member'
    cur.execute(sql)
    rows = cur.fetchall()
    cur.close()
    con.close()
    return render_template('showdatamember.html', headername='data member', datas=rows)

@member.route('/showwithdate', methods = ["POST"])
def Showwithdate():
    if "username" not in session:
        return render_template('login.html',headername='Login System')
    if request.method == "POST":
        dtstart = request.form['dtstart']
        dtend = request.form['dtend']

        con = get_connection()
        cur = con.cursor()
        sql = 'SELECT * FROM tb_member where mem_birthdate between %s and %s'
        cur.execute(sql,(dtstart,dtend))
        rows = cur.fetchall()
        cur.close()
        con.close()
        return render_template('showdatamember.html', headername='data member', datas=rows)







@member.route("/editmember", methods=['POST'])
def Editmember():
    if request.method == 'POST':



        id = request.form['id']
        fname = request.form['fname']
        lname = request.form['lname']
        sex = request.form['sex']
        bdate = request.form['bdate']
        email = request.form['email']
        file = request.files['files']

        if file.filename == '':
            # Update with no pic
            con = get_connection()
            cur = con.cursor()
            sql = """UPDATE tb_member 
                     SET mem_fname=%s, mem_lname=%s, mem_sex=%s, mem_birthdate=%s, mem_email=%s 
                     WHERE mem_id=%s"""
            cur.execute(sql, (fname, lname, sex, bdate, email, id))
            con.commit()
            cur.close()
            con.close()
            return redirect(url_for('member.Showdatamember'))
        else:
            #Update with pic
            file = request.files['files']
            upload_folder = "static/images"
            app_folder = os.path.dirname(__name__)
            img_folder = os.path.join(app_folder, upload_folder)
            file.save(os.path.join(img_folder, file.filename))

            path = upload_folder + "/" + file.filename

            con = get_connection()
            cur = con.cursor()
            sql = """UPDATE tb_member 
                                 SET mem_fname=%s, mem_lname=%s, mem_sex=%s, mem_birthdate=%s, mem_email=%s,mem_pic = %s 
                                 WHERE mem_id=%s"""
            cur.execute(sql, (fname, lname, sex, bdate, email,path,id))
            con.commit()
            cur.close()
            con.close()
            return redirect(url_for('member.Showdatamember'))


@member.route("/deletemember", methods=['POST'])
def Delmember():
    if request.method == 'POST':
        id = request.form['id']
        con = get_connection()
        cur = con.cursor()
        sql = "DELETE FROM tb_member WHERE mem_id=%s"
        cur.execute(sql, (id,))
        con.commit()
        cur.close()
        con.close()
        return redirect(url_for('member.Showdatamember'))


@member.route("/adddatamember")
def Adddatamember():
    if "username" not in session:
        return render_template('login.html',headername='Login System')

    return render_template("adddatamember.html",headername='Add datamember')








@member.route("/adddata", methods=['POST'])
def Adddata():
    if request.method == 'POST':

        file = request.files['files']
        upload_folder = "static/images"
        app_folder = os.path.dirname(__name__)
        img_folder = os.path.join(app_folder, upload_folder)
        file.save(os.path.join(img_folder, file.filename))

        path = upload_folder + "/" + file.filename
        print("============" + app_folder)



        fname = request.form['fname']
        lname = request.form['lname']
        sex = request.form['sex']
        bdate = request.form['bdate']
        email = request.form['email']
        con = get_connection()
        cur = con.cursor()
        sql = "insert into tb_member (mem_fname,mem_lname,mem_sex,mem_birthdate,mem_email,mem_pic) values (%s,%s,%s,%s,%s,%s)"
        cur.execute(sql, (fname,lname,sex,bdate,email,path))
        con.commit()
        cur.close()
        con.close()
        return redirect(url_for('member.Showdatamember'))
