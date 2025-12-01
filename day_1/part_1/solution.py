# Day 1 part 1: Solution
import argparse

parser = argparse.ArgumentParser(description="Advent of code, day 1 part 1")
parser.add_argument("-f", "--filepath", required=True, help="Filepath of puzzle input")

def main():
  args = parser.parse_args()
  # Read inputs
  inputs: list[int] = []
  with open(args.filepath) as file:
    for input in file:
      # A turn to the left >> negative delta
      # A turn to the right >> positive delta 
      direction = input[0] 
      turn_size = int(input[1:])
      delta = -1 * turn_size if direction == "L" else turn_size
      inputs.append(delta)

  print(get_password(inputs))
  
def get_password(deltas: list[int]) -> int:
  # Starting position: 50
  current_position = 50
  zero_count = 0
  # 100 points on the dial
  for delta in deltas: 
    if current_position == 0:
      zero_count += 1
    current_position = (current_position + delta) % 100
  return zero_count




if __name__=="__main__":
    main()
