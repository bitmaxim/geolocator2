from ._anvil_designer import GeolocatorTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables

class Geolocator (GeolocatorTemplate):
  def __init__(self, **properties):
    # You must call self.init_components() before doing anything else in this function
    self.init_components(**properties)

    # Any code you write here will run when the form opens.

  def form_show (self, **event_args):
    # This method is called when the HTML panel is shown on the screen
    self.call_js('geolocator.startPolling')

  def form_hide (self, **event_args):
    # This method is called when the HTML panel is removed from the screen
    self.call_js('geolocator.stopPolling')

  def update_position(self, lat, lng):
    self.raise_event('update_location', lat=lat, lng=lng)

