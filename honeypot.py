from flask import Flask, jsonify, request,redirect
import feedparser
import random
import string
import hashlib
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import time
import logging

app = Flask(__name__)
request_times = {}
request_counts = {}
flag = 0
subs = ""
authenticated_user= None
azerbaijan_news_feed_url = "https://news.day.az/rss/"
static_salt = "password"

logging.basicConfig(filename='honeypot.log', level=logging.INFO)

def fetch_news_data():
    
    rss_feed = feedparser.parse(azerbaijan_news_feed_url)
    news_entries = []

    for entry in rss_feed.entries:
        news_entry = {
            "id": hashlib.sha256(entry.link.encode("utf-8")).hexdigest(),
            "title": entry.title,
            "content": entry.summary,
            "link": entry.link,
        }
        news_entries.append(news_entry)
    return news_entries




# Dummy user data for testing
users = [
    {"id": 1, "username": "admin", "password": "adminpass", "email": "admin@gmail.com", "subs": "Diamond"},
    {"id": 2, "username": "user1", "password": "user1", "email": "user1@gmail.com", "subs": "Gold"},
    {"id": 3, "username": "user2", "password": "user2", "email": "user2@gmail.com", "subs": "Platinum"},
    {"id": 4, "username": "user3", "password": "user3", "email": "user3@gmail.com", "subs": "Gold"},
    {"id": 5, "username": "user4", "password": "user4", "email": "user4@gmail.com", "subs": "Gold"},
    {"id": 6, "username": "user5", "password": "user5", "email": "user5@gmail.com", "subs": "Gold"},
    {"id": 7, "username": "user6", "password": "user6", "email": "user6@gmail.com", "subs": "Diamond"},
    {"id": 8, "username": "user7", "password": "user7", "email": "user7@gmail.com", "subs": "Gold"},
    {"id": 9, "username": "user8", "password": "user8", "email": "user8@gmail.com", "subs": "Platinum"},
    {"id": 10, "username": "user9", "password": "user9", "email": "user9@gmail.com", "subs": "Gold"},
    {"id": 11, "username": "user10", "password": "user10", "email": "user10@gmail.com", "subs": "Gold"},
    {"id": 12, "username": "user11", "password": "user11", "email": "user11@gmail.com", "subs": "Gold"},
    {"id": 13, "username": "user12", "password": "user12", "email": "user12@gmail.com", "subs": "Gold"},
    {"id": 14, "username": "user13", "password": "user13", "email": "user13@gmail.com", "subs": "Gold"},
    {"id": 15, "username": "user14", "password": "user14", "email": "user14@gmail.com", "subs": "Gold"},
    {"id": 16, "username": "user15", "password": "user15", "email": "user15@gmail.com", "subs": "Gold"},
    {"id": 17, "username": "user16", "password": "user16", "email": "user16@gmail.com", "subs": "Diamond"},
    {"id": 18, "username": "user17", "password": "user17", "email": "user17@gmail.com", "subs": "Diamond"},
    {"id": 19, "username": "user18", "password": "user18", "email": "user18@gmail.com", "subs": "Gold"},
    {"id": 20, "username": "user19", "password": "user19", "email": "user19@gmail.com", "subs": "Gold"},
    {"id": 21, "username": "user20", "password": "user20", "email": "user20@gmail.com", "subs": "Gold"},
    {"id": 22, "username": "user21", "password": "user21", "email": "user21@gmail.com", "subs": "Gold"},
    {"id": 23, "username": "user22", "password": "user22", "email": "user22@gmail.com", "subs": "Platinum"},
    {"id": 24, "username": "user23", "password": "user23", "email": "user23@gmail.com", "subs": "Platinum"},
    {"id": 25, "username": "user24", "password": "user24", "email": "user24@gmail.com", "subs": "Gold"},
    {"id": 26, "username": "user25", "password": "user25", "email": "user25@gmail.com", "subs": "Gold"},
    {"id": 27, "username": "user26", "password": "user26", "email": "user26@gmail.com", "subs": "Gold"},
    {"id": 28, "username": "user27", "password": "user27", "email": "user27@gmail.com", "subs": "Gold"},
    {"id": 29, "username": "user28", "password": "user28", "email": "user28@gmail.com", "subs": "Diamond"},
    {"id": 30, "username": "user29", "password": "user29", "email": "user29@gmail.com", "subs": "Gold"},
    {"id": 31, "username": "user30", "password": "user30", "email": "user30@gmail.com", "subs": "Gold"},
    # Add more user entries as needed
]

#Passwords with SHA265 static salt hash'
passwords = [
    {"id": 1, "password": hashlib.sha256((users[0].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 2, "password": hashlib.sha256((users[1].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 3, "password": hashlib.sha256((users[2].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 4, "password": hashlib.sha256((users[3].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 5, "password": hashlib.sha256((users[4].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 6, "password": hashlib.sha256((users[5].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 7, "password": hashlib.sha256((users[6].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 8, "password": hashlib.sha256((users[7].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 9, "password": hashlib.sha256((users[8].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 10, "password": hashlib.sha256((users[9].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 11, "password": hashlib.sha256((users[10].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 12, "password": hashlib.sha256((users[11].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 13, "password": hashlib.sha256((users[12].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 14, "password": hashlib.sha256((users[13].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 15, "password": hashlib.sha256((users[14].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 16, "password": hashlib.sha256((users[15].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 17, "password": hashlib.sha256((users[16].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 18, "password": hashlib.sha256((users[17].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 19, "password": hashlib.sha256((users[18].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 20, "password": hashlib.sha256((users[19].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 21, "password": hashlib.sha256((users[20].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 22, "password": hashlib.sha256((users[21].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 23, "password": hashlib.sha256((users[22].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 24, "password": hashlib.sha256((users[23].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 25, "password": hashlib.sha256((users[24].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 26, "password": hashlib.sha256((users[25].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 27, "password": hashlib.sha256((users[26].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 28, "password": hashlib.sha256((users[27].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 29, "password": hashlib.sha256((users[28].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 30, "password": hashlib.sha256((users[29].get("password", "") + static_salt).encode()).hexdigest()},
    {"id": 31, "password": hashlib.sha256((users[30].get("password", "") + static_salt).encode()).hexdigest()},
]

# Dummy authentication token data for password recovery
verification_tokens = {}

@app.route('/api/register', methods=['POST'])
def register():
    log_data = {
        'method': request.method,
        'path': request.path,
        'headers': dict(request.headers),
        'data': request.get_data(as_text=True),
    }
    logging.info(log_data)

    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    mail = data.get('email')
    id = users[-1].get("id", "") + 1
    if any(user['username'] == username for user in users):
        return jsonify({"message": "Username already exists"}), 400

    new_user = {"id": id, "username": username, "password": password, "email": mail, "subs": "Gold"}
    users.append(new_user)
    print(new_user)
    return jsonify({"message": "Registered successfully!"})


# Route to display news
@app.route('/api/news', methods=['GET'])
def get_news():
    global authenticated_user
    print(flag)
    if flag == 1:
        news_data = fetch_news_data()
        sub = authenticated_user.get('subs', "")
        if sub == "Gold":
            return jsonify(news_data[:5])
        elif sub == "Platinum":
            return jsonify(news_data[:10])
        else:
            return jsonify(news_data[:15])
    else:
        return jsonify({"message": "Authentication failed"}), 401

@app.route('/logoff', methods=['POST'])
def logoff():
    log_data = {
        'method': request.method,
        'path': request.path,
        'headers': dict(request.headers),
        'data': request.get_data(as_text=True),
    }
    logging.info(log_data)

    global flag
    flag=0
    return jsonify({"message": "Disconnection successful"})

@app.route('/api/news/<news_id>', methods=['GET'])
def navigate_to_link(news_id):
    
    # Find the news entry with the specified ID
    news_entry = next((entry for entry in fetch_news_data() if entry['id'] == news_id), None)

    if news_entry:
        # Redirect to the link specified in the news entry
        return redirect(news_entry['link'])
    else:
        return jsonify({"message": "News not found"}), 404
    

# Route for user authentication
@app.route('/api/auth', methods=['POST'])
def authenticate_user():
    log_data = {
        'method': request.method,
        'path': request.path,
        'headers': dict(request.headers),
        'data': request.get_data(as_text=True),
    }
    logging.info(log_data)

    global flag
    global authenticated_user
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    user = next((user for user in users if user['username'] == username and user['password'] == password), None)

    if username != "admin" and flag == 0:
        if user:
            flag = 1
            authenticated_user= user
            return jsonify({"message": "Authentication successful"})
        
        else:
            return jsonify({"message": "Authentication failed"}), 401
    else:
        return jsonify({"message": "Authentication failed"}), 401

# Route for password recovery vulnerability
@app.route('/api/system/verification-codes', methods=['POST'])
def request_verification_code():
    log_data = {
        'method': request.method,
        'path': request.path,
        'headers': dict(request.headers),
        'data': request.get_data(as_text=True),
    }
    logging.info(log_data)

    data = request.get_json()
    username = data.get('username')

    user = next((user for user in users if user['username'] == username), None)

    if user:
        # Generate a random 3-digit token for simplicity
        token = ''.join(random.choices(string.digits, k=3))
        verification_tokens[username] = token
        print("E-Mail: " + user.get("email", "") + " Token: " + token)
        # Simulate sending the token via email (in a real system, this would involve sending an email)
        return jsonify({"message": "Verification code sent successfully"})
    else:
        return jsonify({"message": "User not found"}), 404


# Route to validate verification code
@app.route('/api/system/verification-codes/<token>', methods=['POST'])
def validate_verification_code(token):
    log_data = {
        'method': request.method,
        'path': request.path,
        'headers': dict(request.headers),
        'data': request.get_data(as_text=True),
    }
    logging.info(log_data)

    data = request.get_json()
    username1 = data.get('username')
    ip_address = request.remote_addr
    now = int(time.time())
    key = f"admin_page:{ip_address}"

    username = next((user for user, t in verification_tokens.items() if t == token), None)

    if username1 != "admin":
        if username:
            user = next((user for user in users if user['username'] == username), None)
            # Generate a new password hash (simulating a vulnerable mechanism)
            #new_password = hashlib.sha256(b'newpassword').hexdigest()
            new_password = random.randint(10**9, (10**10)-1)
            user['password'] = str(new_password)
            id = user['id']
            passwords[id-1].update({"password": hashlib.sha256((str(new_password) + static_salt).encode()).hexdigest()})
            print("New Password:" + str(new_password))
            print("New Password(hashed):" + str(hashlib.sha256((str(new_password) + static_salt).encode()).hexdigest()))
            return jsonify({"message": "Verification code is valid. Password recovered successfully:", "new_password": new_password})
        else:
            return jsonify({"message": "Invalid verification code"}), 401
    else:
        if key not in request_counts:
        # If not, add it with a count of 1 and the current timestamp
            request_counts[key] = {'count': 1, 'timestamp': now}
            if username:
                user = next((user for user in users if user['username'] == username), None)
                new_password = str(random.randint(10**9, (10**10)-1))
                user['password'] = new_password
                print("New Password:" + new_password)
                return jsonify({"message": "Verification code is valid. Password recovered successfully:", "new_password": new_password})
            else:
                return jsonify({"message": "Invalid verification code"}), 401
        else:
            # If it is, check the count and timestamp
            count = request_counts[key]['count']
            timestamp = request_counts[key]['timestamp']

            # Check if the time window has passed (2 minutes)
            if now - timestamp > 120:
                # If so, reset the count and update the timestamp
                request_counts[key]['count'] = 1
                request_counts[key]['timestamp'] = now
                if username:
                    user = next((user for user in users if user['username'] == username), None)
                    new_password = str(random.randint(10**9, (10**10)-1))
                    user['password'] = new_password
                    print("New Password:" + new_password)
                    return jsonify({"message": "Verification code is valid. Password recovered successfully:", "new_password": new_password})
                else:
                    return jsonify({"message": "Invalid verification code"}), 401
            elif count < 3:
                # If within the time window and below the limit, increment the count
                request_counts[key]['count'] += 1
                if username:
                    user = next((user for user in users if user['username'] == username), None)
                    new_password = str(random.randint(10**9, (10**10)-1))
                    user['password'] = new_password
                    print("New Password:" + new_password)
                    return jsonify({"message": "Verification code is valid. Password recovered successfully:", "new_password": new_password})
                else:
                    return jsonify({"message": "Invalid verification code"}), 401
            else:
                # If the limit is reached, return 429
                return jsonify({"message": "Rate limit exceeded"}), 429
    
    
""" # Route for password recovery vulnerability 2  kafamiz karisti TAden cevap gelince bakacaz
@app.route('/api/system/password-recovery', methods=['POST'])
def recover_password():
    log_data = {
        'method': request.method,
        'path': request.path,
        'headers': dict(request.headers),
        'data': request.get_data(as_text=True),
    }
    logging.info(log_data)

    data = request.get_json()
    username = data.get('username')

    user = next((user for user in users if user['username'] == username), None)

    if user:
        # Generate a new password hash (simulating a vulnerable mechanism)
        new_password = hashlib.sha256(b'newpassword').hexdigest()
        user['password'] = new_password
        print("New Password:" + new_password)

        return jsonify({"message": "Password recovered successfully"})
    else:
        return jsonify({"message": "User not found"}), 404 """
    
    
# Admin page with rate limiting
@app.route('/admin', methods=['POST'])
def admin_page():
    log_data = {
        'method': request.method,
        'path': request.path,
        'headers': dict(request.headers),
        'data': request.get_data(as_text=True),
    }
    logging.info(log_data)

    ip_address = request.remote_addr
    now = int(time.time())
    key = f"admin_page:{ip_address}"

    global flag
    global authenticated_user
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    # Check if the IP address is in the dictionary
    if key not in request_counts:
        # If not, add it with a count of 1 and the current timestamp
        request_counts[key] = {'count': 1, 'timestamp': now}
        if(username == users[0].get("username", "") and password == users[0].get("password", "")):
            flag = 1
            authenticated_user = users[0]
            return jsonify({"message": "Welcome to the Admin Page"})
        else:
            return jsonify({"message": "Authentication failed!"})
    else:
        # If it is, check the count and timestamp
        count = request_counts[key]['count']
        timestamp = request_counts[key]['timestamp']

        # Check if the time window has passed (2 minutes)
        if now - timestamp > 120:
            # If so, reset the count and update the timestamp
            request_counts[key]['count'] = 1
            request_counts[key]['timestamp'] = now
            if(username == users[0].get("username", "") and password == users[0].get("password", "")):
                flag = 1
                authenticated_user = users[0]
                return jsonify({"message": "Welcome to the Admin Page"})
            else:
                return jsonify({"message": "Authentication failed!"})
        elif count < 3:
            # If within the time window and below the limit, increment the count
            request_counts[key]['count'] += 1
            if(username == users[0].get("username", "") and password == users[0].get("password", "")):
                flag = 1
                authenticated_user = users[0]
                return jsonify({"message": "Welcome to the Admin Page"})
            else:
                return jsonify({"message": "Authentication failed!"})
        else:
            # If the limit is reached, return 429
            return jsonify({"message": "Rate limit exceeded"}), 429


if __name__ == '__main__':
    app.run(debug=True)