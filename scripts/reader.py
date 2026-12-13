import csv

def readFile(filePath : str) -> list[list]:
   with open(filePath, 'r') as stream:
      return list(csv.reader(stream, delimiter=',', quotechar='"'))