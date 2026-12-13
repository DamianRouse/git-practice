import os
import re
import random
from scripts.card import Card

HEADER_TAG = "name"

class CardBase():
  def __init__(self):
    self.cards = []
    self.issues = []
    self.prefix = ""

  def __str__(self):
    return f"CardBase: {len(self.cards)} cards, {len(self.issues)} issues"

  @property
  def empty(self):
    return self.count == 0

  @property
  def count(self):
    return len(self.cards)

  def loadCards(self, rows : list[list]):
    #Check if just empty rows
    if len(rows) == 0:
      self.issues.append("Empty File")
      return

    starter = 2

    #Check if all cards use a prefix in their links
    if rows[0][0] == "prefix":
      self.prefix = rows[0][1]
      #move to next row
      cardRows = rows[1:]
      starter = 3
    else:
      cardRows = rows

    #Check For Header
    if len(cardRows) == 0 or cardRows[0][0] != HEADER_TAG:
      self.issues.append("Invalid File: Missing header row")
      return

    #move to next row
    cardRows = cardRows[1:]
    
    #check if any rows with cards exist
    if len(cardRows) == 0:
      self.issues.append("Invalid File: Missing card rows")
      return

    #attempt to make cards from each card row
    for number, row in enumerate(cardRows, start=starter):
      try:
        newCard = Card(row, self.prefix)
        #Check for duplicate names
        if any(item.name == newCard.name for item in self.cards):
          raise Exception(f"Duplicate name: {newCard.name}")
        self.cards.append(newCard)
      except ValueError as error:
        self.issues.append(f"Record {number}: {error} - needs to be an integer")
      except Exception as error:
        self.issues.append(f"Record {number}: {error}")

    #If no prefix, attempt to find one
    if self.prefix == "":
      #Make a list of just the frontlinks
      filtered = [card[1] for card in cardRows]
      #print(f"Filtered: {filtered}")
      #find the common path then convert back to url path rather than filepath
      self.prefix = os.path.commonpath(filtered)
      self.prefix = self.prefix.replace("\\", "/") + "/" if self.prefix != "" else ""
      self.prefix = re.sub(r"^https:/", "https://", self.prefix)
      #print(self.prefix)

    self.cards = sorted(self.cards,key= lambda x : (x.type, x.name))

  

  def printAll(self):
    print(f"CardBase: {len(self.cards)} cards, {len(self.issues)} issues")
    print(f'Link Prefix: {self.prefix}')
    self.printCards(True)
    self.printIssues()

  def printCards(self, shortLink : bool = False):
    for card in self.cards:
      if shortLink:
        print(f"Name: {card.name}, SFrontLink: {card.shortLink}, Type: {card.type}")
      else:
        print(f"Name: {card.name}, FrontLink: {card.frontLink}, Type: {card.type}")

  def printIssues(self):
    for issue in self.issues:
      print(f"Issue: {issue}")

  def getRandomCard(self) -> Card | None:
    if self.empty:
      return None
    return random.choice(self.cards)

  def getUniqueCards(self, amount : int) -> list[Card] | None:
    if amount <= self.count:
      return random.sample(self.cards, amount)
    return None

  def convertToCSV(self) -> tuple[str, list[str]] | None :
    holderOfStrings = []
    for card in self.cards:
      newFrontURL = re.sub(rf"^{re.escape(self.prefix)}", "", card.frontLink)
      holderOfStrings.append(",".join([card.name,newFrontURL,str(card.type)]))
    return self.prefix, holderOfStrings