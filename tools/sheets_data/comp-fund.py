DATA = {
"title": "Computer Fundamentals",
"intro": "Number systems, binary arithmetic, Boolean algebra, memory and storage sizes, CPU performance, networking basics and common computer terms.",
"formulas": [
 ["Number systems and conversion", [
  ["Place value", "Value = Σ digit × baseᵖᵒˢⁱᵗⁱᵒⁿ;  binary base 2, octal base 8, decimal base 10, hexadecimal base 16"],
  ["Decimal to binary (integer)", "Divide by 2 repeatedly; read the remainders from the last to the first"],
  ["Decimal fraction to binary", "Multiply the fraction by 2 repeatedly; read the integer parts from the first to the last"],
  ["Binary ↔ octal", "Group bits in 3s (from the binary point);  000 to 111 = 0 to 7"],
  ["Binary ↔ hexadecimal", "Group bits in 4s;  0000 to 1111 = 0 to F  (A = 10, B = 11, C = 12, D = 13, E = 14, F = 15)"],
  ["Range of n bits", "Unsigned 0 to 2ⁿ − 1;  signed two's complement −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1;  number of patterns 2ⁿ"],
  ["Complements", "1's complement = invert every bit;  2's complement = 1's complement + 1;  subtraction A − B = A + 2's complement of B"]]],
 ["Binary arithmetic", [
  ["Addition", "0+0 = 0;  0+1 = 1;  1+0 = 1;  1+1 = 10 (sum 0, carry 1);  1+1+1 = 11"],
  ["Subtraction", "0−0 = 0;  1−0 = 1;  1−1 = 0;  0−1 = 1 with a borrow of 1"],
  ["Multiplication", "Same as decimal long multiplication using only 0 and 1"],
  ["BCD", "Each decimal digit is written as 4 bits (0000 to 1001)"]]],
 ["Boolean algebra and logic gates", [
  ["Basic laws", "A + 0 = A;  A · 1 = A;  A + 1 = 1;  A · 0 = 0;  A + A = A;  A · A = A;  A + A′ = 1;  A · A′ = 0"],
  ["De Morgan's laws", "(A · B)′ = A′ + B′;  (A + B)′ = A′ · B′"],
  ["Absorption", "A + A·B = A;  A · (A + B) = A"],
  ["Gates", "AND (A·B), OR (A+B), NOT (A′), NAND, NOR, XOR (A⊕B = A′B + AB′), XNOR"],
  ["Universal gates", "NAND and NOR can build any other gate"]]],
 ["Memory and storage", [
  ["Binary units", "1 byte = 8 bits;  1 KB = 1024 B;  1 MB = 1024 KB;  1 GB = 1024 MB;  1 TB = 1024 GB"],
  ["Addressing", "n address lines → 2ⁿ locations;  memory size = number of locations × word size"],
  ["Address lines needed", "n = log₂ (number of locations)"],
  ["Image size", "Size (bytes) = width × height × bits per pixel / 8"],
  ["Colours", "n bits per pixel gives 2ⁿ colours (8 bit = 256, 24 bit = 16.7 million)"]]],
 ["CPU performance and data transfer", [
  ["Clock period", "T = 1 / f  (f in Hz, T in s)"],
  ["CPU time", "CPU time = (instruction count × CPI) / clock rate"],
  ["MIPS", "MIPS = instruction count / (execution time × 10⁶)"],
  ["Speedup", "Speedup = old time / new time"],
  ["Transfer time", "Time = file size (bits) / data rate (bits per second)"]]],
 ["Networking", [
  ["IPv4 address", "32 bits written as 4 bytes in decimal (0 to 255), for example 192.168.1.1"],
  ["Hosts in a network", "Usable hosts = 2ʰ − 2  (h = host bits)"],
  ["Bandwidth", "Data rate in bits per second;  throughput ≤ bandwidth"],
  ["Network types", "PAN, LAN (room or building), MAN (city), WAN (country or world)"]]],
 ["Codes and text", [
  ["ASCII", "7-bit code (128 characters): 'A' = 65, 'a' = 97, '0' = 48;  lower case = upper case + 32"],
  ["Unicode", "Covers all scripts including Bangla; UTF-8 uses 1 to 4 bytes per character"],
  ["Parity bit", "Extra bit makes the number of 1s even (even parity) or odd (odd parity) to detect single-bit errors"]]]
],
"abbr": [
 ["CPU", "central processing unit"], ["ALU / CU", "arithmetic and logic unit / control unit"], ["RAM / ROM", "random access memory / read only memory"], ["PROM / EPROM / EEPROM", "programmable / erasable / electrically erasable ROM"],
 ["BIOS", "basic input output system"], ["OS", "operating system"], ["GUI / CLI", "graphical user interface / command line interface"], ["HDD / SSD", "hard disk drive / solid state drive"],
 ["USB", "universal serial bus"], ["I/O", "input / output"], ["ASCII", "American Standard Code for Information Interchange"], ["BCD", "binary coded decimal"], ["MSB / LSB", "most / least significant bit"],
 ["LAN / MAN / WAN", "local / metropolitan / wide area network"], ["IP", "internet protocol"], ["TCP", "transmission control protocol"], ["HTTP / HTTPS", "hypertext transfer protocol (secure)"], ["URL", "uniform resource locator"],
 ["WWW", "World Wide Web"], ["ISP", "internet service provider"], ["DNS", "domain name system"], ["DBMS", "database management system"], ["CAD / CAM", "computer-aided design / manufacturing"], ["CPI", "cycles per instruction"], ["FTP / SMTP", "file transfer / simple mail transfer protocol"]
],
"units": [
 ["Information", "—", "bit (b)", "—", "smallest unit: 0 or 1"],
 ["Byte", "B", "byte (B)", "—", "1 byte = 8 bits"],
 ["Memory and file size", "—", "KB, MB, GB, TB", "—", "binary: 1 KB = 2¹⁰ B = 1024 B;  decimal (storage makers): 1 KB = 1000 B"],
 ["Frequency", "f", "hertz (Hz), MHz, GHz", "1/s", "Hz = cycles per second;  1 GHz = 10⁹ Hz"],
 ["Clock period", "T", "ns, µs", "s", "T = 1/f;  1 GHz → 1 ns"],
 ["Data rate", "—", "bps, Kbps, Mbps, Gbps", "—", "bits ÷ seconds;  1 Mbps = 10⁶ bits/s = 0.125 MB/s"],
 ["Access time", "—", "ns, ms", "s", "RAM in ns, disk in ms"],
 ["Resolution", "—", "pixels, dpi", "—", "pixels per inch"],
 ["Instruction rate", "MIPS", "million instructions / s", "1/s", "instructions ÷ (time × 10⁶)"],
 ["Screen colours", "—", "bits per pixel", "—", "2ⁿ colours for n bits"]
],
"conv": [["1 byte", "8 bits"], ["1 KB", "1024 bytes"], ["1 MB", "1024 KB = 1 048 576 B"], ["1 GB", "1024 MB"], ["8 Mbps", "1 MB per second"], ["1 GHz", "10⁹ Hz"]]
}
