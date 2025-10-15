##### BLackJack Casino Style #####

import random
SUITS = ["♠", "♥", "♦", "♣"]
RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
RANK_VALUES = {"2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
"J": 10, "Q": 10, "K": 10, "A": 11} # Ace counts as 11 at first; may drop to 1 to avoid busting

class Card:
  def __init__(self, suit, rank): # Create a card with a suit and rank
    self.suit = suit
    self.rank = rank

  def get_rank(self):
    return self.rank

  def get_suit(self):
    return self.suit

  def __str__(self): # How the card looks when printed
    return f"{self.rank}{self.suit}"


class Deck:
  def __init__(self):
    self.cards = [Card(s, r) for s in SUITS for r in RANKS] # Build all suit×rank combinations
    self.shuffle() # Randomize order immediately

  def shuffle(self):
    random.shuffle(self.cards)

  def deal(self): # Take one card from the "top" of the deck,,, question
    if not self.cards: # If we ever run out (unlikely), rebuild a fresh deck
      self.__init__()
    return self.cards.pop()


class Hand:
  def __init__(self, dealer=False):  #Who the hand belongs to (dealer or player). this false argument differs between player and dealer
  #Default is False so if we do Hand() we get a player hand by default. When we want a dealer hand, we explicitly say: Hand(dealer=True)
    self.dealer = dealer
    self.cards = []
    self.value = 0

  def add_card(self, card): # Add a card and update the hand value
    self.cards.append(card)
    self.value = self.get_value()

  def get_value(self): # Compute Blackjack total
    total = 0
    aces = 0
    for c in self.cards: # First, add values with Aces as 11
      if c.get_rank() == "A":
        aces = aces + 1
      total = total + RANK_VALUES[c.get_rank()]
    while total > 21 and aces > 0: # If busting and we have Aces counted as 11
        total -= 10 # Drop one Ace from 11 → 1 (subtract 10)
        aces -= 1
    return total

  def display_card_image(self, cards):
    #horizontal row of cards using ASCII box art
    def render_card_lines(card, face_up=True):
        
        if not face_up or card is None:
            # Back of card
            return [
                "┌─────────┐",
                "│░░░░░░░░░│",
                "│░░░░░░░░░│",
                "│░░░░░░░░░│",
                "└─────────┘",
            ]
        
        r = card.get_rank()
        s = card.get_suit()
        
        left = f"{r:<2}" if len(r) == 1 else r
        right = f"{r:>2}" if len(r) == 1 else r
        return [
            "┌─────────┐",
            f"│{left}       │",
            f"│    {s}    │",     
            f"│       {right}│",  
            "└─────────┘",
        ]

    # Build 5 rows by concatenating each card’s lines horizontally
    rows = ["", "", "", "", ""]
    for c in cards:
        face_up = c is not None  # None means hidden/back
        lines = render_card_lines(c, face_up=face_up)
        for i in range(5):
            # Add a space between cards for readability
            rows[i] += ("" if rows[i] == "" else " ") + lines[i]
    for line in rows:
        print(line)

  def display(self, show_dealer=False): # Show either full hand or hide dealer's first card
    participant = "Dealer" if self.dealer else "Your"  #declaring the variable value with condition
    if self.dealer and not show_dealer and len(self.cards) > 0: # this is the hide logic
        shown = [None] + self.cards[1:] # Replace first card with None placeholder
        print(f"{participant} cards:")
        self.display_card_image(shown) #first card which is none would be replaced by [???]
        print("Total: ?") # Hide dealer total until reveal
    else:
        print(f"{participant} cards:")
        self.display_card_image(self.cards)
        print(f"Total: {self.get_value()}") # Show actual total
class Money:
  def __init__(self, amount): # Track the player's bankroll
    self.amount = amount

  def add_money(self, amount): # Increase bankroll
    self.amount += amount

  def sub_money(self, amount): # Decrease bankroll
    self.amount -= amount

  def get_bet(self, max_bet=None): # Ask user for a valid bet within their funds
    max_allowed = self.amount if max_bet is None else min(self.amount, max_bet)
    while True:
      bet = input(f"How much do you want to bet?(1 - {max_allowed}): ")
      try:
        if int(bet) < 1:
          print("Bet must be at least 1.")
        elif int(bet) > max_allowed:
          print(f"Bet cannot exceed {max_allowed}.")
        else:
          return int(bet)
      except ValueError: # error checking
        print("Please enter a whole number.")

class Game:
  def __init__(self):
    self.deck = Deck()
    self.bank = None

  def get_move(self): # Ask the player to choose Hit / Stand / Double
    while True:
      move = input("Move: [H]it, [S]tand, [D]ouble: ").strip().lower()
      if move in ("h", "hit"):
        return "H"
      if move in ("s", "stand"):
        return "S"
      if move in ("d", "double", "dd"):
        return "D"
        print("Invalid choice.")

  def input_bankroll(self):
    while True:
      amount = int(input("How much money are you willing to play with? : "))
      try:
        if amount > 0:
          self.bank = Money(amount) # Create bankroll with that amount
          print(f"Great! You'll start wth {amount} credits.")
          return
          print("Amount must be positive.")
      except ValueError:
        print("Please enter a whole number e.g 50 ")


  def deal_initial(self): # Deal 2 cards to player and dealer
    player = Hand(dealer=False)
    dealer = Hand(dealer=True)
    player.add_card(self.deck.deal()) 
    dealer.add_card(self.deck.deal()) 
    player.add_card(self.deck.deal()) 
    dealer.add_card(self.deck.deal()) 
    return player, dealer

  def is_blackjack(self, hand):
    return len(hand.cards) == 2 and hand.get_value() == 21 #to check if the hand is blackjack
  
  def dealer_play(self, dealer):
    print("\nDealer reveals his cards:")
    dealer.display(show_dealer=True) # flip the hidden card and show total
    while dealer.get_value() < 17:
      print("Dealer hits.")
      dealer.add_card(self.deck.deal())
      dealer.display(show_dealer=True) # show updated dealer hand
    if dealer.get_value() >= 17:
      print("Dealer stands.")
    if dealer.get_value() > 21:
      print("Dealer bust")

  def settle_round(self, player, dealer, bet):
    player_score = player.get_value() # player's final total
    dealer_score = dealer.get_value() # dealer's final total
    print(f"\nFinal Scores ---> You: {player_score} | Dealer: {dealer_score}")
    if player_score > 21:
      print("The player BUST. You lost this round.")
    elif dealer_score > 21 or player_score > dealer_score:
      print("You WON!")
      self.bank.add_money(bet + (bet * 2)) # pay back stake and profit to the player
    elif player_score == dealer_score:
      print("It's a draw.PUSH.")
      self.bank.add_money(bet) # return stake only
    else:
      print("Dealer WON.")

  def play_one_hand(self):
    print(f"\nYour money: {self.bank.amount}") # show current money before betting
    bet = self.bank.get_bet() # prompt for a valid bet within funds
    self.bank.sub_money(bet) # remove the stake right away
    player, dealer = self.deal_initial() # do the initial deal
    print("\n====Initial deal====\n")
    dealer.display(show_dealer=False) # show dealer with first card hidden
    player.display(show_dealer=True) # player hand is fully visible

    if self.is_blackjack(player) and self.is_blackjack(dealer):
      print("\nBoth have Blackjack. Push.")
      self.bank.add_money(bet) # give stake back on a tie
      return # hand ends
    if self.is_blackjack(player):
      win = int(1.5 * bet)
      print(f"\nBlackjack! You WON this round!{win}.")
      self.bank.add_money(bet + win)
      return
    if self.is_blackjack(dealer):
      dealer.display(show_dealer=True)
      print("\nThe Dealer has Blackjack. You lost this round :(  ")
      return

    # Player decision loop: Hit / Stand / Double
    double_down = True # double allowed as first decision
    while True:
      if player.get_value() >= 21: # 21 (or bust) ends player decisions
        break
      move = self.get_move() # ask the user what to do

      if move == "H": # HIT → deal one card
        player.add_card(self.deck.deal())
        player.display(show_dealer=True) # show updated player hand
      if player.get_value() > 21: 
        print("\nYou BUST!")
        return
        double_down = False # after hitting once, double is no longer allowed
      elif move == "S": # STAND → end player turn
        print("You stand.")
        break


      elif move == "D": # DOUBLE → double stake, draw one card, then stand
        if not double_down:
          print("Double only allowed as your first move.")
          continue
        if self.bank.amount < bet:
          print("Not enough bankroll to double.")
          continue
        self.bank.sub_money(bet) # pay the extra stake
        bet *= 2
        print(f" doubled to {bet}. One card only->")
        player.add_card(self.deck.deal())
        player.display(show_dealer=True) # show the  updated hand
        if player.get_value() > 21:
          print("You bust after doubling.")
          return
          break # after doubling, player must stand


  # Dealer plays by house rules, then we settle the outcome
    self.dealer_play(dealer)
    self.settle_round(player, dealer, bet)

  def run(self):
    print("+"*25)
    print("Welcome to BlackJack Game")
    print("+"*25,"\n")
    self.input_bankroll()
    while self.bank.amount > 0:
      self.play_one_hand()
      print(f"Your New balance: {self.bank.amount}")
      replay = input("Play again? (y/n): ").strip().lower()
      if replay not in ("y", "yes"):
        break
    print("Thanks for playing the game! See you again.")



if __name__ == "__main__":
  Game().run()


  # my name is sadia




