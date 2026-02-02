import os
import jwt
from flask import jsonify
from datetime import datetime, timezone, timedelta


#======= Create token  =============
# Token creates on registration 
# Token creates on login 
# Token is valid untill user logs out 
def write_token(data:dict): 
    '''   
    :param data: users data from register/ login form
    :type data: dict
    '''
    payload = {
        **data, 
        'date': datetime.now(tz=timezone.utc).isoformat()  # Convert datetime to ISO format string
    }
    token = jwt.encode(payload, key=os.getenv('SECRET'), algorithm='HS256')

    return token  # jwt.encode already returns a string


#======= Validate token ==============
# Token is sent between routes 
# Token is used to grant access for protected routes
def validate_token(token, output=False): 
    '''  
    :param token: jwt token
    :param output: Boolean, toggle token to be returned
    '''
    try: 
        if output: 
            return jwt.decode(token, os.getenv('SECRET'), algorithms=['HS256'] )
        
        jwt.decode(token, os.getenv('SECRET'), algorithms=['HS256'] )
        
    except jwt.exceptions.DecodeError as e: 
        response = jsonify({'message': 'Invalid Token'})
        response.status_code = 401

        return response
    
    
