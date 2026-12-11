from ._anvil_designer import loginTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import re


class login(loginTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    super().__init__(**properties)
    self.rememberme.text = ''
    # Any code you write here will run before the form opens.

  @handle("donthaveaccount", "click")
  def donthaveaccount_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form('signup')

  @handle("login", "click")
  def login_click(self, **event_args):
    """This method is called when the button is clicked"""
    email = self.email.text
    password = self.password.text

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        alert("That is NOT a email...")
        return
    if len(password) < 8:
        alert("That password is so short that an accoun't couldn't have it.")
        return
    try:
      anvil.users.login_with_email(email,password, remember=self.rememberme)
    except anvil.users.AuthenticationFailed:
      alert('Incorrect login details.')
      return
    open_form('main')

  @handle("rememberme", "change")
  def rememberme_change(self, **event_args):
    """This method is called when this checkbox is checked or unchecked"""
    self.rememberme = not self.rememberme






