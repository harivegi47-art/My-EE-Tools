#This is the file containing the multiplexers and demultiplexers we will use in this project
from gates import and_g, or_g, not_g
def mux_2to1(a, b, s):
    if not isinstance(a, int) or not isinstance(b, int) or not isinstance(s, int):
        raise ValueError("Invalid inputs of mux_2to1: all inputs of 'mux_2to1' can only be integers")
    if a not in (0, 1) or b not in (0, 1) or s not in (0, 1):
        raise ValueError("Invalid inputs of mux_2to1: all inputs of 'mux_2to1' should be 0/1/True/False")
    #This mux selects a when s is low and b when s is high
    return int(or_g(and_g(not_g(s), a), and_g(s,b)))

def demux_1to2(s, i):
    #This demux gives i to a when s is low and i to b when s is high
    if not isinstance(s, int) or not isinstance(i, int):
        raise ValueError("Invalid inputs of demux_1to2: all inputs of 'demux_1to2' can only be integers")
    if s not in (0, 1) or i not in (0, 1):
        raise ValueError("Invalid inputs of demux_1to2: all inputs of 'demux_1to2' should be 0/1/True/False")
    return (int(and_g(not_g(s),i)), int(and_g(s,i)))