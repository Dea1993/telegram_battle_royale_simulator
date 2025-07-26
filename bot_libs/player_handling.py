async def add_player(update, context, name):
  #name= " ".join(context.args)
  print(f'add_player: {name}')
  Arena= context.application.bot_data['arena']
  Arena.add_player(name)
  await update.message.reply_text(f'Ecco i giocatori presenti nel mondo do gioco: \n{Arena.get_players()}')

async def get_players(update, context):
  Arena= context.application.bot_data['arena']
  print(f'get_players: {Arena.get_players()}')
  await update.message.reply_text(f'Ecco i giocatori presenti nel mondo do gioco: \n{Arena.get_players()}')

async def get_alive_players(update, context):
  Arena= context.application.bot_data['arena']
  print(f'get_alive_players: {Arena.get_alive_players()}')
  await update.message.reply_text(f'Ecco i giocatori ancora vivi: \n{Arena.get_alive_players()}')

async def get_death_players(update, context):
  Arena= context.application.bot_data['arena']
  print(f'get_death_players: {Arena.get_death_players()}')
  await update.message.reply_text(f'Ecco i giocatori morti x.x: \n{Arena.get_death_players()}')
