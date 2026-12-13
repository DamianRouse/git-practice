class Card:
  def __init__(self, row : list[str, str, int], prefix :str):
    self.name = row[0]
    self.frontLink = prefix + str(row[1])
    self.type = int(row[2])

    if self.frontLink == "":
      raise Exception("Missing front link")
    if self.type > 10 or self.type < 0:
      raise Exception(f"Invalid type: {self.type}")
    if self.name == "":
      raise Exception("Missing name")