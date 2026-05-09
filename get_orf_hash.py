def get_orf_hash(d, frame):
  STOP_CODON = ["TAA", "TAG", "TGA"]
  res = {}
  start = frame - 1
  for k, v in d.items():
    res[k] = []
    for i in range(start, len(v), 3):
      if v[i:i+3] == "ATG":
        left = i + 1
        for j in range(i+3, len(v), 3):
          if v[j:j+3] in STOP_CODON:
            right = j + 3
            res[k].append((left, right))
            break
  
  return res