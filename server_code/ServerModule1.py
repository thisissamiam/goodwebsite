import tim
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
        return ("That is NOT a email...")
        return
    if not re.fullmatch(r"[a-zA-Z0-9_]{1,16}", username):
        alert("Username must be no more then 16 characters (letters, numbers, underscores).")
        return
    if len(password) < 8:
        alert("Your password is weak. Get a better one!")
        return
  
