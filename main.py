import sys
import getopt
from count_records import *
from get_seq_length_hash import *
from get_seq_hash import *
from get_orf_hash import *
from get_repeats_hash import *

opt, a = getopt.getopt(sys.argv[1:], 'f:r:')

o = {}
for k, v in opt:
  o[k] = v

reading_frame = 1
if "-f" in o:
  fval = int(o["-f"])
  if fval < 1 or fval > 3:
    sys.exit("invalid -f input (frame number must be 1, 2, or 3)")
  reading_frame = fval
repeat_len = 3
if "-r" in o:
  rval = int(o["-r"])
  if rval < 1:
    sys.exit("invalid -r input (must be positive integer)")
  repeat_len = rval

if len(a) < 1:
  sys.exit("filename missing from arguments")

filename = a[0]

try:
  fasta_file = open(filename)
except IOError:
  print("File doesn't exist")

n_records = count_records(fasta_file)
seq_hash = get_seq_hash(fasta_file)
seq_lengths = get_seq_length_hash(seq_hash)
orf_hash = get_orf_hash(seq_hash, reading_frame)
repeats_hash = get_repeats_hash(seq_hash, repeat_len)

sorted_seq_lengths = sorted(seq_lengths.keys())
longest_seq_len = sorted_seq_lengths[-1]
shortest_seq_len = sorted_seq_lengths[0]

with open("out.txt", "w") as f:
    f.write(f"Fasta file analysis for {filename}.\n\n")
    f.write(f"Number of records: {n_records}\n\n")
    f.write(f"Longest seq length: {longest_seq_len} - belonging to identifiers: {seq_lengths[longest_seq_len]}\n")
    f.write(f"Shortest seq length: {shortest_seq_len} - belonging to identifiers: {seq_lengths[shortest_seq_len]}\n\n")

    longest_orf = 0
    longest_orf_start = 0
    longest_orf_id = ""
    for k, v in orf_hash.items():
      for o in v:
        if o[1]-o[0] > longest_orf:
          longest_orf = o[1]-o[0]+1
          longest_orf_start = o[0]
          longest_orf_id = k
    f.write(f"Using input reading frame {reading_frame}, longest ORF found: {longest_orf} in seq: {longest_orf_id},starting at position{longest_orf_start}\n\n")

    most_repeats = 0
    most_frequent_repeat = ""
    for k, v in repeats_hash.items():
      if v > most_repeats:
        most_repeats = v
        most_frequent_repeat = k
    all_max_repeat_seqs = [s for s, r in repeats_hash.items() if r == most_repeats]
    
    f.write(f"Most frequent repeats at length {repeat_len} is {all_max_repeat_seqs}, repeated {most_repeats} times\n")
    

fasta_file.close()

# custom computation: longest ORF in seq with ID 16
# max_orf_16 = 0
# for orf in orf_hash["16"]:
#   if orf[1] - orf[0] > max_orf_16:
#     max_orf_16 = orf[1]-orf[0]
# print("max orf for seq with ID 16: ", max_orf_16+1)