# Milestone 4: Program and Reflection
**Function Breakdown:**
- populateDeck() = creates a randomly shuffled deck of 52 cards by by assigning each value and suite to a random spot in the list Deck
- choosePlayerCount() = prompts the reader to list the number of players which can only be between 2 to 6. If the list a number out of the range or a decimal, it will prompt the reader to list the number within the ranger until the reader does it correctly.
- handValue() = calculates the total Blackjack score of a hand of cards, automatically lowering Aces from 11 points to 1 point if needed so the player doesn't go over 21.
- populateHand() = it sets up the game by giving every player 2 starting cards
- drawCard() = sets up a new round
- formatCard() = returns the card's value and suite
- formatHand() = returns two cards that the player is holding
- deal() = opening of the round by printing out each player's cards and totals, while revealing just the dealer's first card
- playerTurn() = goes through each player's turn, it starts asking the first player if they was hit or stand (hit means drawing another card while stand would end their turn and it will move on to the next players turn), when it adds to their hand it will print the new card and updated point total, when the loop ends it will check if the total is greater than 21, if it is then it will print "busted" and the player loses the game, after each loop ends it will move on to the next player's turn
- dealerTurn() = simulates the final turn of the dealer in the blackjack, the deal keeps on drawing cards until their hand reaches 17, the loop ends when the dealer added to their hand 17 new cards or if their hand went over 21, it checks in the end if the dealer's hand went over 21, if it did it says "Dealer Busted!"
- resolveOutcomes() = wraps up the round by declaring who won and who lost, outcomes: 1) if the player went over 21 and the dealer is busted - the player loses, 2) If the player didn't bust and the dealer did - the player wins, 3) if neither busted and the player's score is higher than the dealer's - the player wins, 3) if both have the exact same score - it's a tie , 4)the dealer has the higher score - the player loses
- play() = runs the actual gameplay sequence of a single round once the cards are on the table
- startGame() = launches the entire game from the very beginning in chronological order

# Blackjack
# Milestone 3: Progress Discussion
* What currently works. By this point, aim to have at least one core feature running.
  Currently we are still working on our features but we have some basic features running. A core feature we hope to add soon is the actual gameplay, currently we have the background parts, not the actual interface for users.
* What remains to be completed.
- Actual gameplay as well as scorekeeping
* One challenge or scope concern.
 - How can we make this application well suited to be played on a laptop? This is a question we want to consider moving forth into this project.
* How AI or another resource has been used, if applicable.
 - We haven't used any AI since milestone 2.
* How your team is dividing and combining the work. If your team is using a shared repository, include the link showing commits from each team member. Otherwise, briefly describe who is working on what and how the team is combining its contributions.

**Functions Breakdown:**
getNewCard() = outputs and removes a random card from the list Cards. 
getSum(int counter) = returns the sum of all the cards the players dealt and how far away they are from 21. 
getHint() = returns the probability of the next card increasing the sum to 21

**Additional variables**
List call Deck
- contains all 52 cards (no jokers)

# Milestone 2: Design
1. Pseudocode:
`First outputs a card For Player 1
Asks the user if they want to deal another card
If the P1 says yes, then the code will deal another
card and display the sum of what the cards are, how
far away they are from reaching 21.
Next, it is P2’s turn and the same will be applied to
them.
The rounds will keep on continuing until a player’s
sum hits or surpasses 21.
In each turn, the player can type in “hint” or “Hint”
before they choose to deal another card
The hint shows the probability of the next card
causing the sum to hit 21 by analyzing the rest of the
cards left in the deck.
Then it prompts the question again “Draw another
card?”
The players turn switch alternatively.`

3. Function Breakdown
- getNewCard() = outputs and removes a random card from the list Cards.
- getSum(int counter) = returns the sum of all the cards the players dealt and how
far away they are from 21.
- getHint() = returns the probability of the next card increasing the sum to 21

4. Program Data
The program will contain a list called Deck that contains all 52 cards (no jokers).
It will calculate the sum of all the cards the players dealt by having the function
getSum()’s parameter by getNewCard().

5. Test Examples
    1. Starting the game  
      Input: Start  
      Output: Player 1 draws the 7 of Hearts.  
    2. Player 1 draws another card  
      Input: Yes  
      Output: Player 1 draws the 5 of Spades. Total: 12. Points away from 21: 9.  
    3. Player chooses not to draw  
      Input: No  
      Output: Player 1 ends their turn. It is now Player 2's turn.  
    4. Player requests a hint  
      Input: hint  
      Output: There is a 25% chance that your next card will cause you to reach or  
      exceed 21.
    5. Calculating the sum of multiple cards   
      Input: Player has a 4, 6, and 3.  
      Output: Your total is 13. You are 8 points away from 21.  

6. Use of Ai and Other Resources
a. After placing our pseudocode in Google Gemini, we asked it to point out any gaps
in our plan. It suggested that we should emphasize more on the game-ending
conditions like what happens by the time the deck is completely depleted and both
players still haven't reached 21. Thus, we will also implement a rule in our game
that the player with the sum closest to 21 will win if both player’s sums haven’t
surpassed 21.
# Milestone 1   NOTE: We ended up changing our idea from Solitaire to blackjack. 
Solitaire for Fun!
Adithi Sugur, Svara Raut, Mikita Naurotski
Solitaire is a popular card game that people play for fun and to pass the time. We want to make a digital version so people can play it on their computer without needing physical cards. Our program will let users play a simplified version of Solitaire with a graphical interface. Players will be able to move cards, follow the game rules and try to win.
Shuffle and deal cards: The program will create a 52-card deck, shuffle it, and deal the cards.
Move cards: Players can click on cards and move them between piles using the mouse.
Check moves: The program will make sure moves follow the basic Solitaire rules and reject invalid moves.
Check for a win: The program will tell the player when they have completed the game.
If we finish the main features, we want to add a hint button. It would suggest a legal move when the player gets stuck. This would make the game easier for beginners, but we will focus on getting the main game working first. Additionally, this is a stretch goal because we would have to somehow make our algorithm understand which is the next best move, so essentially have it play solitaire.
Lists to store the deck and card piles.
Loops to shuffle, deal, and process cards.
Conditionals to check if moves are allowed.
Functions to organize different parts of the game.
Randomization to shuffle the deck.
Variables to keep track of cards and game progress.
We used ChatGPT to brainstorm card game ideas and decide if Solitaire was realistic for a first-semester project. It suggested keeping the game simple and making the hint system a stretch goal. We decided to focus on the basic game first and only add extra features if we have time. We may also use AI to understand errors, learn Python concepts, and come up with test cases. We will test our code and make sure we understand how it works. We may also use our course materials and Python documentation. We will focus on making a basic version of Solitaire that works. We will leave out extra features like animations and sound effects unless we have time. We will split the work between our team members and test the features as we build them.

