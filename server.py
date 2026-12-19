from flask import Flask,request, render_template
from datetime import datetime,timedelta

app = Flask(__name__)
chat_messages = []
rooms = []
online_users = []

# post api/room
# get api rooms
# 
# post api/online send username, return list of all online user

@app.route("/api/messages",methods = ["GET"])
def messages():
    return {"messages":chat_messages}

@app.route("/api/chat",methods = ["POST"])
def chat():
    # room = request.json['room']
    username = request.json['username']
    date = request.json['date']
    message = request.json['message']
    chat_messages.append({
        "username": username,
        "message": message,
        "date": date
    })
    return {"messages":chat_messages}

@app.route("/api/online",methods = ["POST"])
def online():
    global online_users
    new_online_users = []
    username = request.json['username']
    found = False

    for user in online_users:
        if username == user['username']:
            user['timestamp'] = datetime.now()
            found = True

        if user['timestamp'] > datetime.now()- timedelta(seconds=30):
            new_online_users.append(user)

    if not found:  
         new_online_users.append({
                "username": username,
                "timestamp": datetime.now()
            })

    online_users = new_online_users
    return {"users":online_users}

@app.route("/")
def hello_world():
    return render_template("index.html")

if __name__ == "__main__": 
    app.run(port = 5001, debug = True)