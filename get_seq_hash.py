def get_seq_hash(file):
  res = {}

  file.seek(0)
  identifier = ""
  for line in file:
    if line[0] == ">":
      identifier = line.split("|")[4].split(" ")[0]
      res[identifier] = ""
    else:
      res[identifier] += line.rstrip()
  
  return res