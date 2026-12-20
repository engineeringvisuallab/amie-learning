DATA = {
"title": "Structured Programming Language (C)",
"intro": "C language rules: data types and sizes, operators, format specifiers, control flow, arrays, strings, pointers, functions, structures and files. Rules and syntax take the place of formulas.",
"formulas": [
 ["Data types and ranges", [
  ["Integer range", "n-bit signed: −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1;  unsigned: 0 to 2ⁿ − 1;  int (32 bit) −2 147 483 648 to 2 147 483 647"],
  ["Sizes on a typical system", "char 1 byte;  short 2;  int 4;  long 4 or 8;  long long 8;  float 4;  double 8;  long double 16"],
  ["Float precision", "float about 6–7 decimal digits;  double about 15–16 digits"],
  ["Type conversion", "char → int → long → float → double (implicit promotion);  cast: (float) a ÷ b"]]],
 ["Operators", [
  ["Arithmetic", "+  −  *  /  %  (integer division truncates: 7 / 2 = 3;  7 % 2 = 1;  7 / 2.0 = 3.5)"],
  ["Relational and logical", "==  !=  <  >  <=  >=;  && (AND)  || (OR)  ! (NOT);  true is non-zero, false is 0"],
  ["Increment", "i++ uses then adds;  ++i adds then uses;  i += 5 means i = i + 5"],
  ["Bitwise", "&  |  ^  ~  <<  >>;  x << n multiplies by 2ⁿ;  x >> n divides by 2ⁿ"],
  ["Precedence (high to low)", "( )  [ ] → ;  unary ! ~ ++ −− ;  * / % ;  + − ;  << >> ;  < <= > >= ;  == != ;  & ;  ^ ;  | ;  && ;  || ;  ?: ;  = ;  ,"],
  ["Conditional operator", "condition ? value_if_true : value_if_false"]]],
 ["Input and output", [
  ["Format specifiers", "%d int;  %ld long;  %f float;  %lf double;  %c char;  %s string;  %x hexadecimal;  %o octal;  %e exponent;  %p pointer"],
  ["Width and precision", "%8.3f prints 8 columns with 3 decimals;  %-5d left aligned"],
  ["Input", "scanf(\"%d\", &x);  gets/fgets for lines;  getchar() reads one character"],
  ["Escape sequences", "\\n new line;  \\t tab;  \\\\ backslash;  \\0 null"]]],
 ["Control flow", [
  ["Loops", "for (init; condition; update);  while (condition);  do { } while (condition);  break leaves, continue skips"],
  ["Number of iterations", "for (i = a; i < b; i += s) runs ⌈(b − a) / s⌉ times"],
  ["switch", "switch (expr) { case const: … break; default: … }  (break needed to stop fall-through)"],
  ["Sum of n numbers", "1 + 2 + … + n = n (n + 1) / 2;  n! = n × (n − 1)!, 0! = 1"]]],
 ["Arrays and strings", [
  ["1-D array address", "address of a[i] = base + i × sizeof(type);  index starts at 0"],
  ["2-D array (row major)", "address of a[i][j] = base + (i × columns + j) × sizeof(type)"],
  ["Array size", "elements = sizeof(a) / sizeof(a[0])"],
  ["String", "char array ending with '\\0';  \"hello\" needs 6 bytes"],
  ["String functions (string.h)", "strlen, strcpy, strcat, strcmp (0 if equal), strrev, strchr, strstr"]]],
 ["Functions and recursion", [
  ["Function form", "return_type name(parameters) { body }  with a prototype before use"],
  ["Call by value / reference", "Value copies the argument;  reference passes the address with a pointer"],
  ["Recursion", "Needs a base case and a smaller call;  factorial f(n) = n × f(n − 1), f(0) = 1;  Fibonacci f(n) = f(n − 1) + f(n − 2)"],
  ["Storage classes", "auto, register, static (keeps value between calls), extern"]]],
 ["Pointers, structures and files", [
  ["Pointer", "int *p = &x;  *p is the value, p is the address;  p + 1 moves by sizeof(int) bytes"],
  ["Dynamic memory", "p = (int *) malloc(n * sizeof(int));  free(p);  calloc zeroes the memory"],
  ["Structure", "struct name { members };  access with . (variable) or -> (pointer)"],
  ["Size of structure", "Sum of members plus padding for alignment"],
  ["File modes", "r read;  w write (erases);  a append;  r+ w+ a+ read and write;  fopen, fclose, fprintf, fscanf, fgets, feof"]]]
],
"abbr": [
 ["ANSI / ISO C", "standard versions of C (C89, C99, C11)"], ["I/O", "input / output"], ["stdio.h", "standard input output header"], ["stdlib.h", "standard library (malloc, exit, rand)"], ["math.h", "mathematical functions"],
 ["EOF", "end of file"], ["NULL", "null pointer"], ["LIFO / FIFO", "last / first in first out"], ["ASCII", "American Standard Code for Information Interchange"], ["IDE", "integrated development environment"],
 ["GCC", "GNU compiler collection"], ["int, char, float, double", "basic data types"], ["sizeof", "operator giving size in bytes"], ["typedef", "gives a new name to a type"], ["const", "value cannot change"]
],
"units": [
 ["char", "—", "1 byte (8 bits)", "—", "stores one character or a small integer (−128 to 127)"],
 ["int", "—", "4 bytes (32 bits)", "—", "−2³¹ to 2³¹ − 1"],
 ["float", "—", "4 bytes", "—", "about 6–7 digits"],
 ["double", "—", "8 bytes", "—", "about 15–16 digits"],
 ["Pointer", "—", "4 or 8 bytes", "—", "holds a memory address (32 or 64 bit system)"],
 ["Memory size", "—", "byte, KB, MB", "—", "1 KB = 1024 bytes"],
 ["Array index", "i", "from 0", "—", "last index = size − 1"],
 ["ASCII code", "—", "0 to 127", "—", "'A' = 65, 'a' = 97, '0' = 48"],
 ["Exit status", "—", "0 means success", "—", "return 0; at the end of main"]
],
"conv": [["1 byte", "8 bits"], ["1 KB", "1024 bytes"], ["'a' − 'A'", "32"], ["Hex 0xFF", "255"], ["Octal 010", "8"]]
}
