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
  # print(deck)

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
  print(players)
  for i in range(players):
    hands.append([])
    hands[i].append(deck.pop())
  for i in range(players):
    hands[i].append(deck.pop())
  # print(hands)

def drawCard():
    if not deck:
        populateDeck()
    return deck.pop()

def formatCard(card):
    value = card.value
    suite = card.suite
    return f'{value} of {suite}'

def formatHand(hand):
    return ', '.join(formatCard(card) for card in hand)

def deal():
  print('Dealing starts!')
  print(f'Your cards are: {hands[0][0][0]} of {hands[0][0][1]} and {hands[0][1][0]} of {hands[0][1][1]}.')
  print(f'Dealer\'s first card is: {hands[players-1][0][0]} of {hands[players-1][0][1]}.')

def play():
  print('Play')

def startGame():
  print('Welcome to a blackjack table!')
  populateDeck()
  choosePlayerCount()
  populateHands()
  deal()
  play()
  

startGame() 