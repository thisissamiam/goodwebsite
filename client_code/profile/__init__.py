from ._anvil_designer import profileTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class profile(profileTemplate):
  def __init__(self, username=None, **properties):
    # Set Form properties and Data Bindings.
    super().__init__(**properties)
    if not username:
      user = anvil.users.get_user()
      if user:
        self.username.text = user['username']
    else:
      self.username.text = username
        
    
