# register, login, logout
from flask import Blueprint, request, jsonify, redirect, render_template, flash, url_for, session
from authtoken import write_token, validate_token
import mysql.connector
from mysql.connector import errorcode
import os 
from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash

load_dotenv()

routes_auth = Blueprint('routes_auth', __name__)

#========== Data Base fucntions =============================
def connect_data_base_users() -> None: 
    cnx = mysql.connector.connect(
        user=os.getenv('USER'), 
        password=os.getenv('PASSWORD'),
        host='localhost', 
        database='dragon_ball_tictactoe'
    )

    return cnx


#=========== Function to check token ==========================
@routes_auth.before_request
def token_requiered():     
    token = session.get('user_token')
    if token: 
        validated = validate_token(token)
        if not validated: 
            return redirect(url_for('routes_auth.login'))
        

#=========== Register route ==========================
@routes_auth.route('/register', methods=['GET','POST'])
def register(): 
    if request.method == 'POST': 
        user_name = request.form.get('name', '').strip().lower()
        user_password = request.form.get('password', '').strip()

        if not user_name or not user_password: 
            flash('All fields requiered', 'danger')
            return redirect(url_for('register'))
        
        if len(user_password) < 6:
            flash('La contraseña ha de contener 6 caracteres minimo.', 'danger')
            return redirect(url_for('register'))

        try: 
            conn = connect_data_base_users()
            cursor = conn.cursor(dictionary=True) 

            cursor.execute('SELECT id FROM users WHERE name=%s', (user_name,))
            existing = cursor.fetchone()
            if existing: 
                flash('Users already registered', 'danger')
                conn.close()
                return redirect(url_for('routes_auth.register'))
            
            password_hash = generate_password_hash(user_password)

            cursor.execute(
                'INSERT INTO users (name, password_hash) VALUES (%s, %s)', 
                (user_name, password_hash)
            )

            conn.commit()
            
            # Get the newly created user
            cursor.execute('SELECT * FROM users WHERE name=%s', (user_name,))
            new_user = cursor.fetchone()
            conn.close()
            
            # Auto-login: Create session and token
            session['user_id'] = new_user['id']
            session['user_name'] = user_name
            session['user_token'] = write_token(new_user)
            
            flash('Registro exitoso! Bienvenido', 'success')
            return redirect(url_for('dashboard'))
        
        except mysql.connector.Error as err:
                if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
                    response = jsonify({"message": "Something is wrong with your user name or password for DataBase connection"})
                    response.status_code = 403 
                    print("Something is wrong with your user name or password for DataBase connection", response)

                elif err.errno == errorcode.ER_BAD_DB_ERROR:
                    response = jsonify({"message": "Database does not exist"})
                    response.status_code = 404
                    print("Database does not exist", response)

                else:
                    db_error = str(err)
                    response = jsonify({"message": db_error})
                    response.status_code = 500
                    print(response)

                return redirect(url_for('register'))   
    else: 
        return render_template('register.html', title='Register Dragon Ball TicTacToe')



@routes_auth.route('/login', methods=['GET','POST'])
def login(): 
    if request.method == 'POST': 
        # do the login 
        user_name = request.form.get('name', '').strip().lower()
        user_password = request.form.get('password', '')

        if not user_name: 
            flash('Todos los campos son obligatorios', 'danger')
            return jsonify({"message": "Please enter name"}), 401
        elif not user_password: 
            flash('Todos los campos son obligatorios', 'danger')
            return jsonify({"message": "Please enter password"}), 401
        elif len(user_password) < 6:
            flash('La contraseña ha de contener 6 caracteres minimo.', 'danger')
        else: 
            try: 
                conn=connect_data_base_users()
                cursor = conn.cursor(dictionary=True)
                query = ("SELECT * FROM users WHERE name=%s")
                cursor.execute(query, (user_name,))
                data_base_user = cursor.fetchone()

                if not data_base_user: 
                    flash('Credenciales incorectas', 'danger')
                    return redirect(url_for('login'))
                
                if not check_password_hash(data_base_user['password_hash'], user_password): 
                    flash('Credenciales incorectas', 'danger')
                    return redirect(url_for('login'))              

                session['user_id'] = data_base_user['id']
                session['user_name'] = data_base_user['name']
                session['user_token'] = write_token(data_base_user)

                flash('Bienvinido', 'success')
                conn.close()

                return redirect(url_for('dashboard'))

            except mysql.connector.Error as err:
                if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
                    response = jsonify({"message": "Something is wrong with your user name or password for DataBase connection"})
                    response.status_code = 403 
                    print("Something is wrong with your user name or password for DataBase connection")

                elif err.errno == errorcode.ER_BAD_DB_ERROR:
                    response = jsonify({"message": "Database does not exist"})
                    response.status_code = 404
                    print("Database does not exist")

                else:
                    print(err)
                    db_error = str(err)
                    response = jsonify({"message": db_error})
                    response.status_code = 500

                return response
       

    else: 
        return render_template('login.html', title='Login Dragon Ball TicTacToe')