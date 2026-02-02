from flask import Flask, render_template, session, jsonify, request, redirect, url_for, flash, Blueprint
import os
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv
from router.authorisation import routes_auth
from router.game import game

from authtoken import write_token, validate_token

load_dotenv()

app = Flask(__name__)

app.register_blueprint(routes_auth)
app.register_blueprint(game)

app.secret_key = os.getenv('SECRET')

@app.route('/')
def index(): 
    return render_template('index.html', title='Dragon Ball TicTacToe')

@app.route('/health')
def ping(): 
    return 'ok', 200



if __name__ == '__main__': 
    app.run(debug=False)