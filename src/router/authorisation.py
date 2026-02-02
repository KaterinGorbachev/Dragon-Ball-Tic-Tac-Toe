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
    # Check if user is already logged in (has valid token)
    token = session.get('user_token')
    if token:
        is_valid = validate_token(token)
        if is_valid:
            # User is logged in with valid token
            # Redirect from login/register to dashboard
            if request.endpoint in ['routes_auth.login', 'routes_auth.register']:
                return redirect(url_for('game.dashboard'))
            return None  # Allow access to other routes
    
    # No token or invalid token
    # Allow access to login and register
    if request.endpoint in ['routes_auth.login', 'routes_auth.register']:
        return None
    
    # For other routes without token, redirect to login
    return redirect(url_for('routes_auth.login'))
        

#=========== Register route ==========================
@routes_auth.route('/register', methods=['GET','POST'])
def register(): 
    if request.method == 'POST': 
        user_name = request.form.get('name', '').strip().lower()
        user_password = request.form.get('password', '').strip()

        if not user_name or not user_password: 
            flash('All fields requiered', 'Error')
            return redirect(url_for('routes_auth.register'))
        
        if len(user_password) < 6:
            flash('La contraseña ha de contener 6 caracteres minimo.', 'Error')
            return redirect(url_for('routes_auth.register'))

        try: 
            conn = connect_data_base_users()
            cursor = conn.cursor(dictionary=True) 

            cursor.execute('SELECT id FROM users WHERE name=%s', (user_name,))
            existing = cursor.fetchone()
            if existing: 
                flash('Users already registered', 'Error')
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
            
            return redirect(url_for('game.dashboard'))
        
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
            flash('Todos los campos son obligatorios', 'Error')
            
        elif not user_password: 
            flash('Todos los campos son obligatorios', 'Error')
            
        elif len(user_password) < 6:
            flash('La contraseña ha de contener 6 caracteres minimo.', 'Error')

        else: 
            try: 
                conn=connect_data_base_users()
                cursor = conn.cursor(dictionary=True)
                query = ("SELECT * FROM users WHERE name=%s")
                cursor.execute(query, (user_name,))
                data_base_user = cursor.fetchone()

                if not data_base_user: 
                    flash('Credenciales incorectas', 'Error')
                    return redirect(url_for('routes_auth.login'))
                
                if not check_password_hash(data_base_user['password_hash'], user_password): 
                    flash('Credenciales incorectas', 'Error')
                    return redirect(url_for('routes_auth.login'))              

                session['user_id'] = data_base_user['id']
                session['user_name'] = data_base_user['name']
                session['user_token'] = write_token(data_base_user)

                conn.close()

                return redirect(url_for('game.dashboard'))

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

                return redirect(url_for('routes_auth.login'))        

    else: 
        return render_template('login.html', title='Login Dragon Ball TicTacToe')
    

@routes_auth.route('/logout')
def logout(): 
    session.clear()
    return redirect(url_for('index'))