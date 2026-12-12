import time
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
from profy import ProfanityFilter
import re



# This is a server module. It runs on the Anvil server,
# rather than in the user's browser.
#
# To allow anvil.server.call() to call functions here, we mark
# them with @anvil.server.callable.
# Here is an example - you can replace it with your own:
#
# @anvil.server.callable
# def say_hello(name):
#   print("Hello, " + name + "!")
#   return 42
#
shield = ProfanityFilter(
    languages=["english"],
    driver="pattern"
)
@anvil.server.callable
def create_account(email,username,password):
  if shield.check(username).is_offensive:
    return 'Your username has been deemed offensive. Please try another one.'
  else:
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return 'That is NOT a email...'
    if not re.fullmatch(r"[a-zA-Z0-9_]{1,16}", username):
        return 'Username must be no more then 16 characters (letters, numbers, underscores)'
    if len(password) < 8:
        return 'Your password is weak. Get a better one!'
    if app_tables.users.get(username=username):
      return 'That username already exists!'
  try:
    user = anvil.users.signup_with_email(email, password)
  except anvil.users.PasswordNotAcceptable:
    return 'That password has been leaked before! You can\'t use that!'
  except anvil.users.UserExists:
      return "That email was already used before..."
  user["username"] = username


@anvil.server.callable
def getprofile(username):
  user = app_tables.users.get(username=username)
  if user:
    profile = []
    profile.append(username)
    profile.append(user['bio'] or 'This user does not have a bio. Sad.')
    return profile
  else:
    return 'That user does not exist.'

@anvil.server.callable(require_user=True)
def updateuser(bio=None):
  if shield.check(bio).is_offensive:
    return('Please change your bio. This has been flagged by our systems as offensive.')
  user = anvil.users.get_user()
  user['bio'] = bio