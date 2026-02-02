from flask import Blueprint, url_for, render_template, redirect, request, session, jsonify
import requests, json
import random 
from authtoken import validate_token


game = Blueprint('game', __name__)


@game.before_request
def token_requiered():     
    token = session.get('user_token')
    if not token: 
        return redirect(url_for('routes_auth.login'))

    # Validate token - returns True if valid, False if invalid
    is_valid = validate_token(token)
    if not is_valid: 
        session.clear()  # Clear invalid session
        return redirect(url_for('routes_auth.login'))



# ========== ROUTES =============

@game.route('/dashboard')
def dashboard(): 
    character_number = random.randrange(1,42)
    print(character_number)
    
    try: 
        character = requests.get(f"https://dragonball-api.com/api/characters/{character_number}")
        
        if character.status_code == 400:
            print(character.status_code)
            return render_template(
                'dashboard.html',
                title = 'Dragon Ball TicTactoe',
                data = ({'name':'Computer', 'ki':'0.0', 'affiliation':'Robot', 'image':''}) 
            )


        data = character.json()               
        
        return render_template(
            'dashboard.html', 
            title ='Dragon Ball TicTactoe', 
            data = data )

    except Exception as e: 
        print(f"Error fetching character: {e}")
        return render_template(
            'dashboard.html',
            title = 'Dragon Ball TicTactoe',
            data = ({'name':'Computer', 'ki':'0', 'affiliation':'Robot', 'image':''}) 
        )


