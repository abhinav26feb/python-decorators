# from flask import Flask
#
# app = Flask(__name__)
#
#
# @app.route('/')
# def hello_world():
#     return 'Hello, World!'
#
# @app.route("/bye")
# def say_bye():
#     return "Bye"
#
# if __name__ == "__main__":
#     app.run()
# ===============================================================
# import time
#
# def delay_decorator(function):
#     def wrapper(*args):
#         time.sleep(2)
#         return function(*args)
#     return wrapper
#
# @delay_decorator
# def eng_greet(name):
#     print(f"Hi {name}! How are you doing {name}?")
#
# def german_greet(name):
#     print(f"Hallo {name}! Wie geht es ihnen? Ich ({name}) bin danke schon.")
#
# german_greet("Honey")
# eng_greet("Honey")
# ===============================================================
class User:
    def __init__(self, name):
        self.name = name
        self.is_logged_in = False

def is_authenticated_decorator(function):
    def wrapper(*args, **kwargs):
        if args[0].is_logged_in:
            function(args[0])
    return wrapper

@is_authenticated_decorator
def create_blog_post(user):
    print(f"This is {user.name}'s new blog post.")

new_user = User("Abhinav")
new_user.is_logged_in = True
create_blog_post(new_user)
