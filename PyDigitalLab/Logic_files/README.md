# Logic files

These files contain the core logic for the project.

## bits.py

This file provides object types for number representation and conversion between different representations.

### class N_Bits

This class takes a numeric value and an intended bit-width, and stores it as a `BitVector` in the form of a Python list. If the given width is not sufficient to represent the value, a `ValueError` is raised.

Example:
```python
Bit = N_Bits(5, 4)
```

- Printing the object prints the bits string.  
  Example: `print(Bit)` → `0101`

- Each bit can be accessed using `obj[index]`.  
  Example: `Bit[1]` → `1`

- Any bit can be reassigned using `obj[index] = value`; the internal `value` attribute is automatically updated.  
  Example: `Bit[3] = 0` changes the bit pattern to `[0, 1, 0, 0]` and updates `Bit.value` to `4`.

### class BCD
This class takes a numerical value and converts it into BCD number representation. Each digit of the input value will be stored as a 4 bit nibble. This class supports 2 digit integers, and if something else is given as input, ValueError is raised. The BCD nibbles are stored as strings in a python array.

Example:
```python
bcd_num = BCD(25)
```
- Printing the object prints the array of BCD nibbles
  Example: `print(bcd_num)` → `['0010', '0101']`

- Each bit can be accessed using `obj[index]`.  
  Example: `bcd_num[1]` → `0101`

- Any bit can be reassigned using `obj[index] = value`; the internal `value` attribute is automatically updated.  (Input given as string)
  Example: `bcd_num[1] = 0` changes the nibble to `"0010"` and updates `bcd_num.value` to `22`.

### valid_width
This function takes the non negative integer value and positive width as input values and return True upon confirming that the given bits can be stored in the provided width measure.

Example
```python
valid_width(2,2)
```
for which the output will be `True`

```python
valid_width(2,1)
```
for which the output will be
`ValueError: Width_validation: The given bits can't be stored in the given width`

## gates.py
This is the file containing all the general gates (1 input and 2 input) which will be used further ahead in the project.

### NOT gate
It takes a single bit input and inverts it.
Example
```python
not_g(0)
```
#### Truth table:
`not_g(0)` → `1`
`not_g(1)` → `0`

### OR gate
It takes 2 bits as input and gives output high even if one of them is high
Example
```python
or_g(0,0)
```

#### Truth table
`or_g(0,0)` → `0`
`or_g(1,0)` → `1`
`or_g(0,1)` → `1`
`or_g(1,1)` → `1`

### AND gate
It takes 2 bits as input and gives output high only if both of them are high
Example
```python
and_g(0,0)
```

#### Truth table
`and_g(0,0)` → `0`
`and_g(1,0)` → `0`
`and_g(0,1)` → `0`
`and_g(1,1)` → `1`

### NAND gate
It takes 2 bits as input and gives inverted output of AND gate
Example
```python
nand_g(0,0)
```

#### Truth table
`nand_g(0,0)` → `1`
`nand_g(1,0)` → `1`
`nand_g(0,1)` → `1`
`nand_g(1,1)` → `0`

### NOR gate
It takes 2 bits as input and gives inverted output of OR gate
Example
```python
nor_g(0,0)
```

#### Truth table
`nor_g(0,0)` → `1`
`nor_g(1,0)` → `0`
`nor_g(0,1)` → `0`
`nor_g(1,1)` → `0`

### XOR gate
It takes 2 bits as input and gives output of OR gate for unequal input and low for equal inputs
Example
```python
xor_g(0,0)
```

#### Truth table
`xor_g(0,0)` → `0`
`xor_g(1,0)` → `1`
`xor_g(0,1)` → `1`
`xor_g(1,1)` → `0`

### XNOR gate
It takes 2 bits as input and gives inverted output of XOR gate
Example
```python
xnor_g(0,0)
```

#### Truth table
`xnor_g(0,0)` → `1`
`xnor_g(1,0)` → `0`
`xnor_g(0,1)` → `0`
`xnor_g(1,1)` → `1`

## clock.py
This is the file containing the class clock which we will be using throughtout the remaining project. (initialized with value 0 at start)
example
```python
clk = clock()
```
 This clock stores 2 values: state and tally.
state is the current value of clock at that instant.
```python
clk.state
```
tally is the total numbers of changes/ticks happened in the clock so far.
```python
clk.tally
```
clock object can change/tick by using the instance method tick:
```python
clk.tick()
```
clock can also be reset (to 0) by using instance method reset:
```python
clk.reset()
```

## latch_and_FF.py
This is the file where basic foundation memory blocks like D Latch and D FlipFlop are present.

### D latch
This is a standard design of D latch built using 4 NAND gates and 1 NOT gate, all used from the previous gates.py files, without any python inbuilt if else statements. Initiates with Q = 0
Example:
```python
dl = D_latch()
```

There are 2 stages to this D Latch: Receiving input and filtering with E and passing those intermediate values into cross coupled NAND gates.
The value in D latch is updated according to D and E when instance method update is called
```python
dl.update(0,1) #D = 0, E = 1
```
The current value of D Latch can be accessed by read method
```python
Q = dl.read()
```

Using the instance method reset in the D_Latch sets the D_latch to initializing conditions.

### D_FF
This is the class used to build a standard master-slave configuration D FlipFlop using the D latches built above. master D latch is given inverse clock and slave latch with clock, making this a standard design of positive edge triggered D FlipFlop. Takes a clock instance as input and initiates with Q = 0
Example
```python
dff = D_FF(clk)
```

As mentioned above, this D Flipflop has 2 stages: Master stage and Slave stage, both containing a D latch each, when clk = 0, master stage functions and grabs the input into itself and when clk = 1, slave stage grabs output of master stage as input to output of DFF, so 2 ticks of clock instance are needed to transmit 1 bit of information through the DFF.
The value of D_FF is updated according to D,clock by calling the instance method update:
```python
dff.update(0) # D = 0
```
clock is generally made to tick by controlling the external clock instance which is being passed down to D FF.
The Q value of D FF can be accessed at any instant by calling read function:
```python
Q = dff.read()
```

Using the instance method reset in the D FF sets the D FF to initializing conditions.

## mux_demux.py
This is the file containing the multiplexers and demultiplexers built using the primitive logic gates from `gates.py`, which will be used for signal routing and control logic further ahead in the project.

### 2-to-1 MUX
It takes two data bits (`a` and `b`) and one select bit (`s`), outputting `a` when `s` is low (`0`) and `b` when `s` is high (`1`).
Example
```python
mux_2to1(0, 1, 1)
```

#### Truth table
`mux_2to1(0,0,0)` → `0`
`mux_2to1(0,0,1)` → `0`
`mux_2to1(0,1,0)` → `0`
`mux_2to1(0,1,1)` → `1`
`mux_2to1(1,0,0)` → `1`
`mux_2to1(1,0,1)` → `0`
`mux_2to1(1,1,0)` → `1`
`mux_2to1(1,1,1)` → `1`

### 1-to-2 DeMUX
It takes one select bit (`s`) and one data input bit (`i`), routing `i` to the first output when `s` is low (`0`) and to the second output when `s` is high (`1`), returning the two output lines as a tuple.
Example
```python
demux_1to2(0, 1)
```

#### Truth table
`demux_1to2(0,0)` → `(0, 0)`
`demux_1to2(0,1)` → `(1, 0)`
`demux_1to2(1,0)` → `(0, 0)`
`demux_1to2(1,1)` → `(0, 1)`

## register.py
This is the file containing the register implementations built using D-Flip-Flops (`latch_and_FF.py`) and 2-to-1 multiplexers (`mux_demux.py`), used for synchronous multi-bit data storage across the project.

### N-Bit Parallel Load Register (`Nbit_ll_register`)
It instantiates an N-bit array of positive-edge-triggered `D_FF` components driven by a shared `clock` instance. Each bit cell pairs a `mux_2to1` with a `D_FF` to implement synchronous load/hold control in hardware without clock gating: when `load` is high (`1`), new parallel input bits are loaded on the clock edge; when `load` is low (`0`), each flip-flop circulates and holds its current stored bit (`Q`).

Example
```python
clk = clock()
reg = Nbit_ll_register(4, clk)
reg.update([1, 0, 1, 0], load=1)
```

#### Methods
- `__init__(N, clk)`
  - Inputs: `N` (`int`, strictly positive, booleans rejected) — bit-width capacity of the register; `clk` (`clock` instance from `clock.py`) — shared synchronization clock.
  - Output: `None` (initializes an `N`-bit register with all flip-flops set to `0`).
- `update(n_inputs, load=1)`
  - Inputs: `n_inputs` (`N_Bits`, `list`, or `tuple` of length `N` containing `0`, `1`, `True`, or `False`) — parallel input bits; `load` (`int` or `bool` in `(0, 1, True, False)`, default `1`) — synchronous control signal (`1` to load `n_inputs`, `0` to hold current state).
  - Output: `None` (routes either the current stored bits or `n_inputs` through `mux_2to1` into each `D_FF`).
- `read()`
  - Inputs: None.
  - Output: `str` — the current stored `N`-bit state as a binary string (e.g., `'1010'`).
- `reset()`
  - Inputs: None.
  - Output: `None` (asynchronously resets all `N` flip-flops in the register to `0`).