from ._anvil_designer import profileTemplate
from anvil import *
import anvil.server
import anvil.users
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class profile(profileTemplate):
  def __init__(self, profile=None, **properties):
    # Set Form properties and Data Bindings.
    super().__init__(**properties)
    if not profile: # This will happen if they click on their OWN profile
      user = anvil.users.get_user()
      if user:
        self.editbio.visible = True
        self.done.visible = True
        self.username.text = 'Your profile: ' + user['username']
    else:
      self.username.text = profile[0]
      self.bio.content = profile[1]

  @handle("back", "click")
  def back_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form('main')

  @handle("done", "click")
  def done_click(self, **event_args):
    """This method is called when the button is clicked"""
    result = anvil.server.call('updateuser', self.editbio.text)
    if result:
      alert(result)
        
    
