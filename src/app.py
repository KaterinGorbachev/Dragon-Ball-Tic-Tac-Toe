from flask import Flask, render_template, session, jsonify, request, redirect, url_for, flash
import os
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash
from dotenv import load_dotenv

from authtoken import write_token, validate_token

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv('SECRET')


if __name__ == '__main__': 
    app.run