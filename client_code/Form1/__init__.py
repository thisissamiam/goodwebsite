from ._anvil_designer import Form1Template
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.users
import random
words = ['apple','bananna','orange','cat','jumped','flew','trust','dog','found','rabbit']
text = ''
class Form1(Form1Template):
  def __init__(self, **properties):
    super().__init__(**properties)

  @handle("", "show")
  def form_show(self, **event_args):
    global text
    """This method is called when the form is shown on the page"""
    for i in range(10):
     text += random.choice(words) + ' '
    text = text[0:len(text)-1]
    self.label_2.text = text

  @handle("text_box_1", "pressed_enter")
  def text_box_1_pressed_enter(self, **event_args):
    """This method is called when the user presses Enter in this text box"""
    if self.text_box_1.text == text:
      self.label_2.text = 'you won!'
    else:
      self.label_2.text = 'you lost :('
  
