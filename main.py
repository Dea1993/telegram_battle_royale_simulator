import random as _random
from entities import weapon_syms as _wsyms
from entities import arena as _arena

def init_arena(players= None, weapons= None):
  return _arena.BrSimArena(players, weapons)

def run_events(Arena):
  #A event for each player:
  pass
