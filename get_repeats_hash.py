def get_repeats_hash(d, n):
  res = {}

  for v in d.values():
    for i in range(len(v) - n + 1):
      sub = v[i:i+n]
      if sub in res:
        res[sub] += 1
      else:
        res[sub] = 1
  
  return res