from pathlib import Path
from scripts.reader import readFile
from scripts.cardBase import CardBase


def main():
  print("Hello World")
  rows = readFile(Path("data/cards.csv"))
  cardBase = CardBase()
  cardBase.loadCards(rows)
  #print(cardBase)
  cardBase.printAll()
  #cardBase.printCards()
  #cardBase.printIssues()


if __name__ == "__main__":
    main()