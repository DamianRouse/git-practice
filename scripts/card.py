class Card:
  def __init__(self, row : list[str, str, int | str], prefix :str = ""):
    self.name = row[0]
    self.frontLink = prefix + str(row[1]).strip()
    self._type = int(row[2])

    if self.name == "":
      raise Exception("Missing name")
    if self.frontLink == "":
      raise Exception("Missing front link")
    if not self.isValidType(self._type):
      raise Exception(f"Invalid type: {self._type}")

  def __str__(self) -> str:
    return f'Name: {self.name} SFrontLink: {self.shortLink} Type: {self._type}'

  @property
  def type(self) -> int:
    return self._type

  @property
  def shortLink(self) -> str:
    return self.frontLink[-5:]

  @staticmethod
  def isValidType(type : int) -> bool:
    return type > 0 and type <= 10
  
  @staticmethod
  def validTypeDescription() -> str:
    return "Type must be an integer between 1 and 10"
  
  @classmethod
  def makeFromCard(cls, card : Card) -> Card | None:
    if card is None:
      return None
    return card.makeCopy()

  def makeCopy(self) -> Card | None:
    return Card([self.name, self.frontLink, str(self.type)])

  def whatAreYou(self) -> str:
    return "Regular Card"


#Currently mostly just cards always set to type 7
class SpecialCard(Card):
  def __init__(self, row : list[str, str, int | str], prefix :str = ""):
    super().__init__(row, prefix)
    self._type = 7
  
  @classmethod
  def makeFromCard(cls, card : Card) -> SpecialCard:
    if card is None:
      return None
    return cls([card.name, card.frontLink, card._type])

  def makeCopy(self) -> SpecialCard:
    return SpecialCard([self.name, self.frontLink, self._type])

  def whatAreYou(self) -> str:
    return "Special Card"

 
  