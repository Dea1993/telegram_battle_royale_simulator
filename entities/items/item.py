import random as _random

class BrSimItem():

  # test 
  def __init__(self):
    self.coord_x= 0
    self.coord_y= 0

  def get_name(self):
    return self.name

  def get_item_type(self):
    return self.item_type

  def get_weight(self):
    return self.weight

  def is_weapon(self):
    return False

  def is_cure(self):
    return False

  def get_item_coordinates(self):
    return self.coord_x, self.coord_y

  def set_item_coordinates(self, x, y):
    self.coord_x= x
    self.coord_y= y
