from ._anvil_designer import signupTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import re


class signup(signupTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    super().__init__(**properties)

    # Any code you write here will run before the form opens.
    if anvil.users.get_user():
      open_form('main')

  @handle("alreadyhaveaccount", "click")
  def alreadyhaveaccount_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form('login')

  @handle("signup", "click")
  def signup_click(self, **event_args):
    """This method is called when the button is clicked"""
    username = self.username.text
    email = self.email.text
    password = self.password.text
    # VIBCODE WARNING im not freaking doing this myself just the regex here
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        alert("That is NOT a email...")
        return
    if not re.fullmatch(r"[a-zA-Z0-9_]{1,16}", username):
        alert("Username must be no more then 16 characters (letters, numbers, underscores).")
        return
    if len(password) < 8:
        alert("Your password is weak. Get a better one!")
        return
    # okie end copy and paste vibecode
    result = anvil.server.call(
        'create_account',
        email,
        username,
        password
    )
    alert(result)
    




