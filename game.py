import random

players = 0
# dealer's hand is always last(hands[players - 1])
hands = []
suites = ['hearts', 'spades', 'clubs', 'diamonds']
values = [2,3,4,5,6,7,8,9,10,'jack', 'queen', 'king', 'ace']
deck = [0]*52

# Fill the deck with randomly shuffled cards
def populateDeck():
  order = list(range(0,52))
  random.shuffle(order)
  i = 0
  for suite in suites:
    for value in values:
      deck[order[i]] = (value, suite)
      i+=1

# Choose how players can be in the game, minimum 2, maximum 6
def choosePlayerCount():
  global players
  while players < 2 or players > 6:
    try:
      players = int(input('How many players (including dealer, 2 to 6): '))
    except ValueError:
      print('Please enter a whole number between 2 and 6.')

# Returns the value of a single card
def cardValue(card):
  value, _ = card
  if value in ('jack', 'queen', 'king'):
      return 10
  if value == 'ace':
      return 11
  return value

# Returns the total value of a hand of cards
def handValue(hand):
  total = 0
  aces = 0
  for value, _ in hand:
    if value in ('jack', 'queen', 'king'):
      total += 10
    elif value == 'ace':
      total += 11
      aces += 1
    else:
      total += value

  while total > 21 and aces > 0:
    total -= 10
    aces -= 1

  return total

# Fill the hands of players and dealer with cards in the start of the game
def populateHands():
  global hands, deck, players
  hands = []
  for i in range(players):
    hands.append([])
    for _ in range(2):
      hands[i].append(drawCard())

# Return the popped card from the top of the deck
def drawCard():
  if not deck:
      populateDeck()
  return deck.pop()

# Returns the description of a card in the format of: {value} of {suite}. Ex: 3 of spades
def formatCard(card):
  value = card[0]
  suite = card[1]
  return f'{value} of {suite}'

# Returns the descriptions of all cards in a hand. Ex: 3 of spades, jack of clubs, king of hearts
def formatHand(hand):
    return ', '.join(formatCard(card) for card in hand)

# Reveal what cards players and dealer have in the start of the game
def deal():
  print('\nDealing starts!')
  for i in range(players - 1):
    if i == 0:
      label = 'Your cards'  
    else:
      label = f'Player {i + 1} cards'  
    print(f'{label}: {formatHand(hands[i])} (total: {handValue(hands[i])})')

  print(f"Dealer's first card is: {formatCard(hands[players - 1][0])}.\n")

# Return a hint for a given hand accounting for the dealer's upcard
def getHint(hand, dealerUpcard):
  total = handValue(hand)
  dealerUp = cardValue(dealerUpcard)

  if total <= 11:
    return 'Hint: You should hit, cannot bust with one card.'
  if total >= 17:
    return 'Hint: You should stand, your total is already strong.'
  if dealerUp >= 7:
    return 'Hint: You should hit, dealer shows a strong card (7 or higher).'
  return 'Hint: You should stand, dealer shows a weak card (2 to 6), so dealer has a higher bust chance.'

# Main logic of the game, players take turns to hit, stand or get a hint
def playerTurn(playerIndex):
  hand = hands[playerIndex]
  dealerUpcard = hands[players - 1][0]
  if playerIndex == 0:
    name = 'You'
  else:
    name = f'Player {playerIndex + 1}'

  while handValue(hand) < 21:
    choice = input(f'{name} ({handValue(hand)}) — (h)it or (s)tand or (hint)? ').strip().lower()
    if choice in ('h', 'hit'):
      card = drawCard()
      hand.append(card)
      print(f'{name} drew {formatCard(card)} (total: {handValue(hand)})')
    elif choice == 'hint':
      print(getHint(hand, dealerUpcard))
    elif choice in ('s', 'stand'):
      break
    else:
      print("Enter 'h' to hit or 's' to stand or 'hint' to get a hint.")

  if handValue(hand) > 21:
      print(f'{name} busted!')

# Dealer stands or hits
def dealerTurn():
    dealerHand = hands[players - 1]
    print(f"\nDealer reveals: {formatHand(dealerHand)} (total: {handValue(dealerHand)})")

    while handValue(dealerHand) < 17:
      card = drawCard()
      dealerHand.append(card)
      print(f'Dealer drew {formatCard(card)} (total: {handValue(dealerHand)})')

    if handValue(dealerHand) > 21:
      print('Dealer busted!')

# Resolve the game based on the amount of points that each player has
def resolveOutcomes():
  dealerTotal = handValue(hands[players - 1])
  if dealerTotal > 21:
    dealerBusted = True
  else:
    dealerBusted = False

  print('\n--- Results ---')
  for i in range(players - 1):
    total = handValue(hands[i])
    if i == 0:
      name = 'You'
    else:
      name = f'Player {i + 1}'

    if total > 21:
      result = 'Bust (Lose)'
    elif dealerBusted:
      result = 'Win'
    elif total > dealerTotal:
      result = 'Win'
    elif total == dealerTotal:
      result = 'Push (Tie)'
    else:
      result = 'Lose'

    print(f'{name}: {total} vs Dealer: {dealerTotal} -> {result}')

# High level function that makes the game go, makes the players take turns and then let's the dealer take their turn
def play():
  for i in range(players - 1):
    playerTurn(i)

  anyActive = False
  for i in range(players - 1):
    if handValue(hands[i]) <= 21:
        anyActive = True

  if anyActive:
      dealerTurn()
  else:
      print('\nAll players busted; dealer skips turn.')

  resolveOutcomes()

# Starts the game
def startGame():
  print('Welcome to a blackjack table!')
  populateDeck()
  choosePlayerCount()
  populateHands()
  deal()
  play()
  

startGame() 