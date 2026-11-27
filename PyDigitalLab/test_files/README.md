# Test_Files
These are the files in which the code done in Logic_files is tested and confirmed as valid/correct. Each file tests different things

## test_gates.py
This file is responsible for test all the gates (not, or, and, nand, nor, xor, xnor) implemented in Logic_files/gates.py
It does so by using standard assert statements and using dictionaries present in the file to compare the truth table logic.
Run the file to use it.

## test_latch_and_FF.py
This file contains all exhaustive test cases used to test and validate the functioning and correctness of D_Latch and D_FF classes which are in latch_and_FF.py in Logic_files

### Test cases of D_Latch
#### Test case 1: Basic initialization truth table implementation
These test the dlatch created for all the initial possibilities of configurations.

#### Test case 2: Checking whether it preserves it's earlier value (Holding of D_Latch)
These test cases check whether Q changes if E is switched off, and hence checking the holding property.

#### Test case 3: Transparency of D_Latch when enabled.
These test cases check whether Q properly follows D during the stages where E is active.

### Test cases for D_FlipFlop
#### Test case 1: Initialization
This checks whether the initial initialization of D FF works as intended.

#### Test case 2: Reset condition:
This checks whether the reset instance methods works as intended.

#### Test case 3: D_FlipFlop example functioning
These give an example demonstration and general function of D FF

#### Test case 4: Showing D_FlipFlop only changes with change in clock
This is a distinction case between D latch and D FF. D latch has level-sensitive transparency, whereas D FF edge-triggered sampling. This checks that.

#### Test case 5: Showing in DFF only transition state matters
D latch follows D as long as E is active and hence before conditions matter, whereas D FF only transmits during transition so before conditions or changes doesnt effect it. This check that

## test_mux_demux.py
This file is responsible for exhaustively verifying the combinational routing functions (`mux_2to1` and `demux_1to2`) implemented in `Logic_files/mux_demux.py`.
It iterates through every possible binary input combination—all 8 combinations of `(a, b, s)` for the 2-to-1 MUX and all 4 combinations of `(s, i)` for the 1-to-2 DeMUX—and uses standard `assert` statements against reference truth-table dictionaries to ensure every output matches expected hardware behavior.
Run the file to use it.

## test_register.py
This file is responsible for verifying the synchronous parallel-load register implementation (`Nbit_ll_register`) in `Logic_files/register.py` across sequential timing, control signals, and register capacities.

It validates the component using standard `assert` statements across six test scenarios:
1. initialization: Instantiates `clk = clock()` and `fourbit_reg = Nbit_ll_register(4, clk)` and verifies that `fourbit_reg.read()` initializes all internal flip-flops to `0` (`'0000'`).
2. Load active testing: Confirms that 4-bit patterns supplied both as a Python list (`[1, 0, 1, 0]`) and as an `N_Bits` vector instance (`test_bv = N_Bits(5, 4)`) are latched properly into `fourbit_reg` across positive `clk.tick()` transitions (`'1010'` and `'0101'`).
3. Testing load = 0 (Holding action): Ensures that calling `fourbit_reg.update([1, 0, 1, 0], 0)` preserves the stored value (`'0101'`) across `clk.tick()` transitions even when new input bits are applied.
4. Clock edge sensitivity: Verifies that calling `fourbit_reg.update([1, 0, 1, 0])` while `clk.state` remains constant high (`1`) or transitions across a falling edge (`1 -> 0` via `clk.tick()`) does not alter `fourbit_reg.read()` (`'0101'`).
5. Reset: Confirms that calling `fourbit_reg.reset()` immediately clears `fourbit_reg.read()` back to `'0000'`.
6. variety of register bits capacity demonstration: Demonstrates proper initialization across varying register capacities using `onebit_reg = Nbit_ll_register(1, clk)` (`onebit_reg.read() == '0'`) and `eightbit_reg = Nbit_ll_register(8, clk)` (`eightbit_reg.read() == '00000000'`).

Run the file to execute the register test suite.