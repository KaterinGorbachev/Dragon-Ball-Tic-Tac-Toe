# **DRAGON BALL TicTacToe**

A fun, themed Tic Tac Toe web application built using Flask and enriched with character data from the Dragon Ball API. Players enjoy a familiar strategic game with Dragon Ball character visuals. 

----


## Installation 

1. Clone the repository:
```bash
    git clone https://github.com/KaterinGorbachev/Dragon-Ball-Tic-Tac-Toe.git
```
2. Navigate to the project directory:
```bash
    cd Dragon-Ball-Tic-Tac-Toe
```
3. Create a virtual environment and activate it:
```bash
    python -m virtualenv venv
    python -m venv venv\Scripts\activate
```
4. Install the required packages:
```bash
    pip install -r requirements.txt
```
5. Set up the database:
   - Ensure you have MySQL installed and running.
   - Create a new database for the application: run create_database.sql script in your MySQL environment.
6. Set up environment variables:
   - Create a `.env` file in the root directory.
   - Add your secret key:
   ```
   SECRET=your_secret_key
   ```
   - Replace `your_secret_key` with a strong secret key of your choice.
   - Create MySQL database and add the connection URI to the `.env` file:
   ```
    DATABASE_URI=mysql+pymysql://username:password@localhost/dbname
    ```
    or 
    - Create MySQL user and password and add to the `.env` file:
    ```
    DB_USER=username
    DB_PASSWORD=password
    DB_HOST=localhost
    DB_NAME=dbname
    ```
7. requirements.txt file contains all necessary dependencies. It was created using:
```bash
    pip freeze > requirements.txt
```
8. Dependencies: 
```bash
pip install Flask python-dotenv requests PyJWT
pip install mysql-connector-python
```
----


## Running the Application

1. Start the Flask application:
```bash
    python src/app.py
```
2. Open your web browser and navigate to `http://localhost:5000` to access the application.


### Features
- User Registration and Authentication
- Play Tic Tac Toe with Dragon Ball character themes
- Fetch character data from Dragon Ball API
- 2 game levels: Easy and Hard, depending on the Ki of the opponent
- View your Game History
- Responsive Design for various devices


### Technologies Used
- Flask
- MySQL
- API Integration
- HTML/CSS/JavaScript
- Jinja2 Templating
- JWT for Authentication
- Tailwind CSS


## Authentication Token Management
- Token is generated upon user Registration and Login using JWT.
- Token is stored in a session cookie for secure access.
- Token validation is performed before each request to Dashboard, Login and Register to ensure user authenticity.
- Absence or invalid tokens redirect users to the Login page for re-authentication.
- Tokens does not have expiration time for simplicity, but can be modified to include expiration as needed.
- Session cleared upon Logout to ensure security.




