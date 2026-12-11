from ._anvil_designer import mainTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.users
import random
from anvil.js.window import document
import time



words = [
  "apple",
  "banana",
  "orange",
  "cat",
  "jumped",
  "flew",
  "trust",
  "dog",
  "found",
  "rabbit",
  "spark",
  "cow",
  "chicken",
  "sheep",
  "aquamarine",
  "diamond",
  "hand",
  "star",
  "platinum",
  "purple",
  "yellow",
  "green",
  "cards",
  "frog",
  "killer",
  "queen",
  "gaurd",
  "king",
  "knight",
  "shark",
  "bishop",
  "rook",
  "pawn",
  "castle",
  "promotion",
  "absolute",
  "force",
  "mwehehehehehe",
  "expansion",
  "grape",
  "noble",
  "evil",
  "great",
  "deliberate",
  "beta",
  "festering",
  "sacrifice",
  "says",
  "heaven",
  "the",
  "ran",
  "strike",
  "you're"
  "fat",
  "blast",
  "spirit",
  "jolly",
  "present",
  "candy",
  "tree",
  "decorations",
]


class main(mainTemplate):
  def __init__(self, **properties):
    self.start_time = time.time()
    super().__init__(**properties)
    self.text = ""
    self.currenttext = ""
    self.usertext = ""
    self.timer_1.interval = 0
    self.rich_text_1.format = "restricted_html"
    document.addEventListener("keydown", self.on_keydown)
    self.typetimer.interval = 10
    self.lastwordnumber = 0
    self.timerstarted = False

    self.user.text = (anvil.users.get_user() or {}).get('username') # or {} make it so if no user logged in it will try to get username out of a empty list, which will be none. aka prevents from crashing

  def on_keydown(self, event):
    self.youtube_video_1.visible = False
    if len(event.key) == 1:
      self.usertext += event.key
    elif event.key == "Backspace":
      self.usertext = self.usertext[0 : len(self.usertext) - 1]
    else:
      return
    if not self.timerstarted:
      self.start_time = time.time()
      self.timerstarted = True
    """This method is called when the text in this text box is edited"""
    self.currenttext = ""
    for number in range(len(self.usertext)):
      if number < len(self.text):
        if self.usertext[number] == self.text[number]:
          self.currenttext += (
            '<span style="color: green">' + self.text[number] + "</span>"
          )
        else:
          self.currenttext += (
            '<span style="color: red">' + self.text[number] + "</span>"
          )
    if self.usertext == self.text:
      self.rich_text_1.content = "GOOD JOB!!!!"
      self.timer_1.interval = 1
      
      self.WPM.text = 'Your WPM: ' + str(round((len(self.text)/5) * (60/(time.time() - self.start_time)),2))
      return
    self.rich_text_1.content = self.currenttext

  @handle("", "show")
  def form_show(self, **event_args):
    """This method is called when the form is shown on the page"""
    for i in range(10):
      self.text += random.choice(words) + " "
    self.text = self.text[0 : len(self.text) - 1]
    self.label_2.text = self.text

  @handle("timer_1", "tick")
  def timer_1_tick(self, **event_args):
    """This method is called Every [interval] seconds. Does not trigger if [interval] is 0."""
    self.timer_1.interval = 0
    
    self.youtube_video_1.visible = True
    self.rich_text_1.content = ""
    self.text = ""
    self.currenttext = ""
    self.usertext = ""
    for i in range(10):
      self.text += random.choice(words) + " "
    self.text = self.text[0 : len(self.text) - 1]
    self.label_2.text = self.text
    self.lastwordnumber = 0
    self.timerstarted = False

  @handle("user", "click")
  def user_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form('profile')

  @handle("search", "pressed_enter")
  def search_pressed_enter(self, **event_args):
    """This method is called when the user presses Enter in this text box"""
    if app_tables.users.get(self.search.text):
      open_form('profile', username=self.search.text)
    else:
      alert("That user does not exist.")

    
    
    

