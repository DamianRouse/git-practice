import os
import re
from scripts.card import Card

class CardBase():
  def __init__(self):
    self.cards = []
    self.issues = []
    self.linkStart = ""

  def loadCards(self, rows : list[list]):
    print("Loading cards...")

    if len(rows) == 0:
      self.issues.append("Empty File")
      return

    if rows[0][0] == "linkStart":
      self.linkStart = rows[0][1]
      cardRows = rows[2:]

      if len(rows) > 1 and rows[1][0] == "name":
        hasHeader = True
      else:
        self.issues.append("Invalid File: Missing header row")
        return
    elif rows[0][0] == "name":
      hasHeader = True
      cardRows = rows[1:]
    else:
      self.issues.append("Invalid File: Missing header row")
      return
 

    if len(cardRows) == 0:
      self.issues.append("Invalid File: Missing card rows")
      return

    for number, row in enumerate(cardRows, start=0):
      try:
        newCard = Card(row, self.linkStart)
        if any(item.name == newCard.name for item in self.cards):
          raise Exception(f"Duplicate name: {newCard.name}")
        self.cards.append(newCard)
      except ValueError as error:
        self.issues.append(f"Record {number}: {error} - needs to be an integer")
      except Exception as error:
        self.issues.append(f"Record {number}: {error}")

    if self.linkStart == "":
          filtered = [card[1].strip() for card in cardRows if card[1] != ""]
          #print(f"Filtered: {filtered}")
          self.linkStart = os.path.commonpath(filtered)
          self.linkStart = self.linkStart.replace("\\", "/") + "/"
          self.linkStart = re.sub(r"^https:/", "https://", self.linkStart)
          #print(self.linkStart)

  def __str__(self):
    return f"CardBase: {len(self.cards)} cards, {len(self.issues)} issues"

  def printAll(self):
    print(f"CardBase: {len(self.cards)} cards, {len(self.issues)} issues")
    print(f'Link Start: {self.linkStart}')
    self.printCards(True)
    self.printIssues()

  def printCards(self, shortLink : bool = False):
    for card in self.cards:
      if shortLink:
        print(f"Name: {card.name}, Front Link: {card.frontLink[-5:]}, Type: {card.type}")
      else:
        print(f"Name: {card.name}, Front Link: {card.frontLink}, Type: {card.type}")

  def printIssues(self):
    for issue in self.issues:
      print(f"Issue: {issue}")