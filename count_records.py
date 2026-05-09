def count_records(file):
  count = 0
  file.seek(0)

  for line in file:
    if line[0] == ">":
      count += 1

  return count