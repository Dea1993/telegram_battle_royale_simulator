import random as _random
from entities import weapon_syms as _wsyms
from entities import arena as _arena

def init_arena(players= None, weapons= None):
  return _arena.BrSimArena(players, weapons)

def run_events(Arena):
  #A event for each player:
  pass

def local_debug():
  players= [{'name': 'Crystal'}, {'name': 'Andrea'}, {'name' : 'giampi'}]
  w= _wsyms.KNIFE
  #weapons= [{_wsyms.WEAPONS[w]['name' ]: 1}]
  weapons= [{w: 1}]

  Arena= init_arena(players, weapons)
  print(f'Players: {Arena.get_players()}')
  print(f'Weapons: {Arena.get_weapons()}')
  while (len(Arena.get_alive_players()) > 1):
    #Start a day
    run_events(Arena)

    #At 23:59:
    Arena.next_day()
    #End of day
