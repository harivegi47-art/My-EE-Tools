#This is the file containing the exhaustive set of test cases of mux_demux.py file
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent/ "Logic_files"))
import mux_demux
#Test cases for mux
mux_2to1_list = {(0,0,0):0, (0,0,1):0, (0,1,0):0, (0,1,1):1, (1,0,0):1, (1,0,1):0, (1,1,0):1, (1,1,1):1}
demux_1to2_list = {(0,0):(0,0), (0,1):(1,0), (1,0):(0,0), (1,1):(0,1)}

print("Testing mux and Demux:")
for a in range(2):
    for b in range(2):
        for s in range(2):
            assert mux_demux.mux_2to1(a, b, s) == mux_2to1_list[(a, b, s)], f"Testing failed at mux_2to1 input ({a},{b},{s})"

for s in range(2):
    for i in range(2):
        assert mux_demux.demux_1to2(s, i) == demux_1to2_list[(s, i)], f"Testing failed at demux_1to2 input ({s},{i})"

print("All mux and Demux functions are giving intended outputs")