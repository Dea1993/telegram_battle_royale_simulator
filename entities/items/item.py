import random as _random
from entities import resource as _resource

class BrSimItem(_resource.BrSimResource):

  def is_item(self):
    return True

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
