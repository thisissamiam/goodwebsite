from ._anvil_designer import Form1Template
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.users
import random
from anvil.js.window import document
words = ['apple','banana','orange','cat','jumped','flew','trust','dog','found','rabbit']
text = ''
currenttext = ''
usertext = ''
class Form1(Form1Template):
  def __init__(self, **properties):
    super().__init__(**properties)
    self.rich_text_1.format = "restricted_html"
    document.addEventListener("keydown", self.on_keydown)
  def on_keydown(self, event):
    global usertext
    if len(event.key) == 1:
      usertext += event.key
    elif event.key == 'Backspace':
      usertext = usertext[0:len(usertext)-1]
    global currenttext
    """This method is called when the text in this text box is edited"""
    currenttext = ''
    for number in range(len(usertext)):
      if number < len(text):
        if usertext[number] == text[number]:
          currenttext += '<span style="color: green">' + text[number] + '</span>'
        else:
          currenttext += '<span style="color: red">' + text[number] + '</span>'
    self.rich_text_1.content = currenttext

  @handle("", "show")
  def form_show(self, **event_args):
    global text
    """This method is called when the form is shown on the page"""
    for i in range(10):
     text += random.choice(words) + ' '
    text = text[0:len(text)-1]
    self.label_2.text = text





  
