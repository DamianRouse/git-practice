class Card:
  def __init__(self, row : list[str, str, int], prefix :str):
    self.name = row[0]
    self.frontLink = prefix + str(row[1])
    self._type = int(row[2])

    if self.frontLink == "":
      raise Exception("Missing front link")
    if self._type < 0 or self._type > 10:
      raise Exception(f"Invalid type: {self._type}")
    if self.name == "":
      raise Exception("Missing name")

  @property
  def type(self):
    return self._type

  @classmethod
  def makeTemp(cls, otherCard : Card, newType :int):
    return cls([otherCard.name, otherCard.frontLink, str(newType)], otherCard.linkStart)

  @staticmethod
  def isValidType(type : int) -> bool:
    return type > 0 and type <= 10

  @staticmethod
  def validTypeDescription() -> str:
    return "Type must be an integer between 1 and 10"

  def whatAreYou(self):
    return "Regular Card"

class SpecialCard(Card):
  def __init__(self, row : list[str, str, int], prefix :str):
    super().__init__(row, prefix)
    if self._type == 1:
      raise Exception(f"Invalid type for a Special Card: {self._type}")

  def whatAreYou(self):
      return "Special Card"
  