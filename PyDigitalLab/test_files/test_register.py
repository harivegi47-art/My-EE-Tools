#This is the file which contains the testing statements for register classes.
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent/ "Logic_files"))
from clock import clock
#Testing for Nbit_ll_register
from register import Nbit_ll_register

#1.initialization
clk = clock()
fourbit_reg = Nbit_ll_register(4,clk)
assert fourbit_reg.read() == "0000", f"Nbit_ll_register: 1: Initialization initial read failed"

#2.Load active testing
fourbit_reg.update([1,0,1,0])
clk.tick()
fourbit_reg.update([1,0,1,0]) #Output should be #1010 for read
assert fourbit_reg.read() == "1010", f"Nbit_ll_register: 2: 1010 array input failed"

#Testing with a BitVector of bits.py
from bits import N_Bits
test_bv = N_Bits(5,4)
clk.tick()
fourbit_reg.update(test_bv)
clk.tick()
fourbit_reg.update(test_bv) #Output should be 0101 for read
assert fourbit_reg.read() == "0101", f"Nbit_ll_register: 2: N_Bits value 5 input case failed"

#3.Testing load = 0 (Holding action)
clk.tick()
fourbit_reg.update([1,0,1,0], 0)
clk.tick()
fourbit_reg.update([1,0,1,0], 0) #Output should stay 0101
assert fourbit_reg.read() == "0101", f"Nbit_ll_register: 3: load = 0 hold case failed"

#4.Clock edge sensitivity
fourbit_reg.update([1,0,1,0]) #clock state = 1, no update happens in register
assert fourbit_reg.read() == "0101", f"Nbit_ll_register: 4: clock sensitivity when clock constant high failed"
clk.tick() #This is a falling edge, still output wouldn't change
fourbit_reg.update([1,0,1,0])
assert fourbit_reg.read() == "0101", f"Nbit_ll_register: 4: clock sensitivity for falling clock failed"

#5.Reset
fourbit_reg.reset()
assert fourbit_reg.read() == "0000", f"Nbit_ll_register: 5: reset failed"

#6. variety of register bits capacity demonstration
onebit_reg = Nbit_ll_register(1,clk)
assert onebit_reg.read() == "0", f"Nbit_ll_register: 6: one bit register failed"
eightbit_reg = Nbit_ll_register(8,clk)
assert eightbit_reg.read() == "00000000", f"Nbit_ll_register: 6: eight bit register failed"
print("All register test cases passed.")