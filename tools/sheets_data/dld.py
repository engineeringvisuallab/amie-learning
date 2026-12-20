DATA = {
"title": "Digital Logic Design",
"intro": "Number systems and codes, Boolean algebra, logic gates, K-maps, combinational circuits, flip-flops, counters, registers and memory.",
"formulas": [
 ["Number systems and codes", [
  ["Place value", "Value = Σ digit × baseᵖᵒˢⁱᵗⁱᵒⁿ;  bases 2, 8, 10, 16"],
  ["Conversion", "Binary ↔ octal: groups of 3 bits;  binary ↔ hex: groups of 4 bits;  decimal → binary: divide by 2 repeatedly"],
  ["Range of n bits", "Unsigned 0 to 2ⁿ − 1;  signed 2's complement −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1"],
  ["Complements", "1's complement: invert all bits;  2's complement: 1's complement + 1;  A − B = A + 2's complement of B"],
  ["Codes", "BCD: 4 bits per decimal digit;  Gray code changes one bit at a time;  parity bit makes the number of 1s even or odd"]]],
 ["Boolean algebra", [
  ["Basic laws", "A + 0 = A;  A·1 = A;  A + 1 = 1;  A·0 = 0;  A + A = A;  A·A = A;  A + A′ = 1;  A·A′ = 0"],
  ["De Morgan", "(A·B)′ = A′ + B′;  (A + B)′ = A′·B′"],
  ["Absorption and consensus", "A + A·B = A;  A + A′B = A + B;  AB + A′C + BC = AB + A′C"],
  ["XOR", "A ⊕ B = A′B + AB′;  A ⊕ A = 0;  A ⊕ 1 = A′"],
  ["Canonical forms", "SOP: sum of minterms Σ m(…);  POS: product of maxterms Π M(…);  n variables have 2ⁿ minterms"],
  ["Duality", "Swap AND with OR and 0 with 1 to get the dual expression"]]],
 ["Gates and K-maps", [
  ["Universal gates", "NAND and NOR can build any gate;  NOT = NAND with joined inputs"],
  ["K-map grouping", "Groups of 1, 2, 4, 8 … (2ᵏ) adjacent cells;  a group of 2ᵏ cells removes k variables;  wrap around the edges"],
  ["Don't care", "Use X as 0 or 1 to make groups larger"],
  ["Gate count", "Two-level NAND–NAND realises an SOP expression"]]],
 ["Combinational circuits", [
  ["Half adder", "Sum = A ⊕ B;  Carry = A B"],
  ["Full adder", "Sum = A ⊕ B ⊕ C_in;  C_out = A B + C_in (A ⊕ B)"],
  ["Half and full subtractor", "Difference = A ⊕ B, Borrow = A′ B;  full: D = A ⊕ B ⊕ B_in"],
  ["Multiplexer", "2ⁿ data inputs need n select lines;  Y = Σ m_i D_i"],
  ["Decoder, encoder", "n to 2ⁿ decoder;  2ⁿ to n encoder"],
  ["Comparator", "A = B: XNOR of each bit;  A > B decided from the most significant bit"]]],
 ["Flip-flops", [
  ["SR", "Q⁺ = S + R′ Q  (S R = 0)"],
  ["JK", "Q⁺ = J Q′ + K′ Q"],
  ["D", "Q⁺ = D"],
  ["T", "Q⁺ = T ⊕ Q = T Q′ + T′ Q"],
  ["Race-around", "Occurs in JK with J = K = 1 and a long clock pulse;  cured by master–slave or edge triggering"]]],
 ["Counters, registers, memory", [
  ["Flip-flops needed", "n = ⌈log₂ N⌉ for a mod-N counter;  n flip-flops count 2ⁿ states"],
  ["Ripple counter", "Modulus 2ⁿ;  frequency of last stage = f / 2ⁿ"],
  ["Ring and Johnson counters", "Ring: n states;  Johnson (twisted ring): 2n states"],
  ["Shift register", "Serial in serial out takes n clock pulses to move n bits"],
  ["Memory", "Size = 2ⁿ words × m bits, with n address lines and m data lines;  total bits = 2ⁿ × m"],
  ["ADC resolution", "Step size = V_ref / 2ⁿ;  DAC output = V_ref × (digital value / 2ⁿ)"],
  ["Maximum clock frequency", "f_max = 1 / (t_pd + t_setup)"]]]
],
"abbr": [
 ["MSB / LSB", "most / least significant bit"], ["BCD", "binary coded decimal"], ["SOP / POS", "sum of products / product of sums"], ["K-map", "Karnaugh map"], ["MUX / DEMUX", "multiplexer / demultiplexer"],
 ["FF", "flip-flop"], ["SR / JK / D / T", "set–reset, JK, data, toggle flip-flop"], ["CLK", "clock"], ["PRE / CLR", "preset / clear"], ["SISO / SIPO / PISO / PIPO", "shift register types"],
 ["ROM / RAM / PLA", "read only memory / random access memory / programmable logic array"], ["ADC / DAC", "analog to digital / digital to analog converter"], ["TTL / CMOS", "transistor–transistor logic / complementary MOS"],
 ["t_pd", "propagation delay"], ["ALU", "arithmetic and logic unit"], ["HDL / VHDL", "hardware description language"], ["FPGA", "field programmable gate array"]
],
"units": [
 ["Bit", "—", "bit", "—", "0 or 1"],
 ["Word", "—", "bits, bytes", "—", "8, 16, 32 or 64 bits"],
 ["Frequency", "f", "Hz, MHz, GHz", "1/s", "clock cycles per second"],
 ["Propagation delay", "t_pd", "ns", "s", "1 ns = 10⁻⁹ s"],
 ["Clock period", "T", "ns", "s", "T = 1 / f"],
 ["Logic level", "V", "volt (V)", "kg·m²/(s³·A)", "TTL: high ≥ 2.0 V, low ≤ 0.8 V, supply 5 V"],
 ["Memory size", "—", "bit, byte, KB", "—", "2ⁿ × m bits"],
 ["Resolution", "—", "bits, V/step", "—", "V_ref ÷ 2ⁿ per least step"],
 ["Fan-out", "—", "number of gates", "—", "gates one output can drive"]
],
"conv": [["1 byte", "8 bits"], ["1 KB", "1024 bytes"], ["Hex F", "1111 binary = 15"], ["2⁸", "256"], ["2¹⁰", "1024"]]
}
