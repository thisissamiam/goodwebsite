from ._anvil_designer import signupTemplate
from anvil import *
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class signup(signupTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    super().__init__(**properties)

    # Any code you write here will run before the form opens.

  @handle("alreadyhaveaccount", "click")
  def alreadyhaveaccount_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form('login')

  @handle("signup", "click")
  def signup_click(self, **event_args):
    """This method is called when the button is clicked"""
    self.username = self.username.text
    self.email = self.email.text
    self.password = self.password.text




