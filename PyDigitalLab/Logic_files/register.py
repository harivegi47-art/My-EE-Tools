#This is the file containing all classes concerned with registers
from clock import clock
from latch_and_FF import D_FF
from mux_demux import mux_2to1

class Nbit_ll_register:
    def __init__(self,N,clk):
        if not isinstance(clk, clock):
            raise TypeError(f"Register {self}: clk given as input should be of class clock in Logic_files/clock.py")
        if not isinstance(N, int) or isinstance(N, bool) or N <= 0:
            raise ValueError(f"Register {self}: Bits capacity (N) should be strictly a positive integer (not even a boolean)")
        self.clk = clk
        self.N = N
        self.dffs = [D_FF(clk) for x in range(N)]
            

    def update(self, n_inputs, load = 1):
        if (len(n_inputs) != self.N):
            raise ValueError(f"The no. of bit inputs provided should be N = {self.N}")
        
        for i in range(self.N):
            if n_inputs[i] not in (0,1,True,False):
                raise ValueError(f"Register {self}: update: all the bits given as inputs should be in 0/1/True/False")
            self.dffs[i].update(mux_2to1(self.dffs[i].read(), int(n_inputs[i]), load))

    def read(self):
        return "".join(str(dff.read()) for dff in self.dffs)

    def reset(self):
        for i in range(self.N):
            self.dffs[i].reset()