def get_seq_length_hash(d):
  res = {}
  for id, seq in d.items():
    if len(seq) not in res:
      res[len(seq)] = [id]
    else:
      res[len(seq)].append(id)

  return res