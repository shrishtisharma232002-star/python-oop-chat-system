from datetime import datetime

class User:
    def __init__(self,username):
        self.username=username##Because self.username creates an instance attribute belonging to the object. Simply writing username = username would only assign the parameter to itself and would not store it as an attribute of the object.

    def join_chatroom(self,chatroom):
        chatroom.add_user(self)##When you call an instance method using an object, Python automatically passes that object as the first argument, which is received by self.

    def leave_chatroom(self,chatroom):
        chatroom.remove_user(self)

    def send_message(self,chatroom,content):
        chatroom.send_message(self,content)


class Message:
    def __init__(self,sender,content):##यहाँ self का मतलब है नया बनने वाला Message object।
        self.sender=sender
        self.content=content
        self.timestamp=datetime.now()##kyuki ye ek fxn hai to ()

    def display(self):
        print(
            f"[{self.timestamp.strftime('%H:%M:%S')}]",
            f"{self.sender.username}:{self.content}"
        ) 

class ChatRoom:
    def __init__(self,room_name):
        self.room_name=room_name
        self.users=[]
        self.messages=[]

    def add_user(self,user):
        if user not in self.users:
            self.users.append(user)
            print(f"{user.username} joined  {self.room_name}")
        else:
            print(f"{user.username} is already in the chatroom")

    def remove_user(self,user):
        if user in self.users:
            self.users.remove(user)
            print(f"{user.username} left {self.room_name}")

        else:
            print(f"{user.username} is not in the {self.room_name}")    


    def send_message(self,sender,content):
        if sender in self.users:
            message=Message(sender,content)####making object of Message class
            self.messages.append(message)
            print("Message sent successfully!")

        else:
            print("Sender doesn't exist!")


    def view_chat_history(self):
        print(f"\n---    chat History : {self.room_name}---")

        if not self.messages:
            print("no message yet")
        else:
            for message in self.messages:
                message.display() 


user1=User("Shrishtu")
user2=User("shradha")
user3=User("Rahul")

room1=ChatRoom("Python Lecture")



user1.join_chatroom(room1)
user2.join_chatroom(room1)
user3.join_chatroom(room1)

user1.send_message(room1,"Hello!")
user2.send_message(room1,"What are you doing?")
user3.send_message(room1,"Hey! guyzzz!")


room1.view_chat_history()


user2.leave_chatroom(room1)

user2.send_message(room1,"I'm back guyzzz!")

room1.view_chat_history()






                           






                  







