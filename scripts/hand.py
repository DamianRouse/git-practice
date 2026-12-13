from scripts.card import Card
from scripts.card import SpecialCard
from scripts.cardBase import CardBase

class Hand:
  def __init__(self, cards):
    self.cards = [card.makeCopy() for card in cards]

  def __str__(self):
    return f"Hand: {len(self.cards)} cards"

  @property
  def empty(self):
    return len(self.cards) == 0

  @property
  def count(self):
    return len(self.cards)

  def printHand(self):
    print(f"Hand: {len(self.cards)} cards")
    for card in self.cards:
      print(card)

  def addCard(self, card : Card|SpecialCard|None):
    if card is not None:
      self.cards.append(card.makeCopy())

  def removeCard(self, card : Card|SpecialCard|None):
    if not card is Card and not card is SpecialCard :
      return False
    for i, c in enumerate(self.cards):
      if c.name == card.name:
        del self.cards[i]
        return True
    return False

  def clearHand(self):
    self.cards.clear()

  def hasCard(self, card):
    return any(c.name == card.name for c in self.cards)

  def tellWhatYourCardsAre(self):
    for card in self.cards:
      print(card.whatAreYou())

  def getCardByName(self, name : str) -> Card|None:
    for c in self.cards:
      if c.name == name:
        return c
    return None

  def getCardByIndex(self, index : int) -> Card|None:
    if index < 0 or index >= len(self.cards):
      return None
    return self.cards[index]

  def drawUniques(self, cardBase : CardBase, number : int, repeats : int = False):
    if cardBase.count < number and repeats == False:
      print("Not even cards for", number, "cards without repeats")

    if repeats:
      for i in range(number):
        card = cardBase.getRandomCard()
        self.addCard(card)
    else:
      if cardBase.count < number:
        print("Not even cards for", number, "cards without repeats")
        return
      else:
        uniques = cardBase.getUniqueCards(number)
        for i in uniques:
          self.addCard(i)

      
       

