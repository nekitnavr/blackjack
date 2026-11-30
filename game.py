import random

players = 0
hands = []
suites = ['hearts', 'spades', 'clubs', 'diamonds']
values = [2,3,4,5,6,7,8,9,10,'jack', 'queen', 'king', 'ace']
deck = [0]*52

def populateDeck():
  order = list(range(0,52))
  random.shuffle(order)
  i = 0
  for suite in suites:
    for value in values:
      deck[order[i]] = (value, suite)
      i+=1

def choosePlayerCount(playerCount = None):
  global players
  while players < 2 or players > 6:
    try:
      players = int(input('How many players (including dealer, 2 to 6): '))
    except ValueError:
      print('Please enter a whole number between 2 and 6.')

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

def populateHands():
  global hands, deck, players
  hands = []
  for i in range(players):
    hands.append([])
    for _ in range(2):
      hands[i].append(drawCard())

def drawCard():
  if not deck:
      populateDeck()
  return deck.pop()

def formatCard(card):
  value = card[0]
  suite = card[1]
  return f'{value} of {suite}'

def formatHand(hand):
    return ', '.join(formatCard(card) for card in hand)

def deal():
  print('\nDealing starts!')
  for i in range(players - 1):
    if i == 0:
      label = 'Your cards'  
    else:
      label = f'Player {i + 1} cards'  
    print(f'{label}: {formatHand(hands[i])} (total: {handValue(hands[i])})')

  print(f"Dealer's first card is: {formatCard(hands[players - 1][0])}.\n")

def playerTurn(playerIndex):
  hand = hands[playerIndex]
  if playerIndex == 0:
    name = 'You'
  else:
    name = f'Player {playerIndex + 1}'

  while handValue(hand) < 21:
    choice = input(f'{name} ({handValue(hand)}) — (h)it or (s)tand? ').strip().lower()
    if choice in ('h', 'hit'):
      card = drawCard()
      hand.append(card)
      print(f'{name} drew {formatCard(card)} (total: {handValue(hand)})')
    elif choice in ('s', 'stand'):
        break
    else:
        print("Enter 'h' to hit or 's' to stand.")

  if handValue(hand) > 21:
      print(f'{name} busted!')

def dealerTurn():
    dealerHand = hands[players - 1]
    print(f"\nDealer reveals: {formatHand(dealerHand)} (total: {handValue(dealerHand)})")

    while handValue(dealerHand) < 17:
      card = drawCard()
      dealerHand.append(card)
      print(f'Dealer drew {formatCard(card)} (total: {handValue(dealerHand)})')

    if handValue(dealerHand) > 21:
      print('Dealer busted!')
      
def resolveOutcomes():
  dealerTotal = handValue(hands[players - 1])
  if dealerTotal > 21:
    dealer_busted = True
  else:
    dealer_busted = False

  print('\n--- Results ---')
  for i in range(players - 1):
    total = handValue(hands[i])
    if i == 0:
      name = 'You'
    else:
      name = f'Player {i + 1}'

    if total > 21:
      result = 'Bust (Lose)'
    elif dealer_busted:
      result = 'Win'
    elif total > dealerTotal:
      result = 'Win'
    elif total == dealerTotal:
      result = 'Push (Tie)'
    else:
      result = 'Lose'

    print(f'{name}: {total} vs Dealer: {dealerTotal} -> {result}')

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

def startGame():
  print('Welcome to a blackjack table!')
  populateDeck()
  choosePlayerCount()
  populateHands()
  deal()
  play()
  

startGame() 