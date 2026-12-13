import csv

def readFile(filePath : str) -> list[list]:
  with open(filePath, 'r') as stream:
    return list(csv.reader(stream, delimiter=',', quotechar='"'))

def saveFile(prefix : str, rows : list[str], destPath : str):
  with open(destPath, "w", encoding="utf-8") as stream:
    stream.write("prefix," + prefix + "\n")
    stream.write("name,frontLink,type\n")
    stream.write("\n".join(rows))