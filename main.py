from entities import arena as _arena

def init_arena(players= None, items= None):
  return _arena.BrSimArena(players, items)

def run_events(Arena):
  #A event for each player:
  pass
