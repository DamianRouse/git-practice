from pathlib import Path
from scripts.reader import readFile
from scripts.reader import saveFile
from scripts.cardBase import CardBase
from scripts.hand import Hand
from scripts.card import Card
from scripts.card import SpecialCard

def TestCardBase(cardBase : CardBase):
  cardBase.printAll()

def TestHand(hand : Hand, cardBase : CardBase):
  hand.clearHand()
  hand.drawUniques(cardBase, 5)
  hand.printHand()
  hand.tellWhatYourCardsAre()

def TestSpecialCard(specialCard : SpecialCard, hand: Hand):
  hand.addCard(specialCard)
  hand.printHand()
  hand.tellWhatYourCardsAre()
  print(specialCard)

def main():
  print("Hello World")
  rows = readFile(Path("data/cards.csv"))

  assert len(rows) > 0, "No cards found"

  cardBase = CardBase()
  cardBase.loadCards(rows)
  TestCardBase(cardBase)
  assert not cardBase.empty, "CardBase is empty"
  
  newHand = Hand([])
  for i in range(5):
    card = cardBase.getRandomCard()
    newHand.addCard(card)
  #TestHand(newHand, cardBase)
  assert not newHand.empty, "Hand is empty"

  cardToBeUsed = newHand.getCardByIndex(newHand.count - 1)
  specialCard = SpecialCard.makeFromCard(cardToBeUsed)
  #TestSpecialCard(specialCard, newHand)
  assert not specialCard is None, "Hand is empty"
  
  saveFile(*cardBase.convertToCSV(), Path("data/writtenCards.csv"))


if __name__ == "__main__":
  main()