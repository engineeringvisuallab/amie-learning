DATA = {
"title": "Object Oriented Programming Language",
"intro": "Object oriented concepts with C++ and Java rules: classes, constructors, inheritance, polymorphism, templates, exceptions and the standard library. Rules take the place of formulas.",
"formulas": [
 ["Core concepts", [
  ["Four pillars", "Encapsulation (data hiding in a class), abstraction, inheritance (reuse), polymorphism (one name, many forms)"],
  ["Class and object", "A class is the blueprint;  an object is an instance created with new or by declaration"],
  ["Access specifiers", "public: anywhere;  protected: class and derived classes;  private: class only (default for class in C++)"],
  ["this pointer", "Points to the current object;  used to resolve name conflicts and return *this"],
  ["static members", "Shared by all objects, one copy;  static functions can use only static data"]]],
 ["Constructors and destructors", [
  ["Constructor", "Same name as the class, no return type, runs when the object is created"],
  ["Kinds", "Default, parameterised, copy constructor ClassName(const ClassName &obj)"],
  ["Destructor", "~ClassName(), no arguments, runs when the object ends; releases resources"],
  ["Order of calls", "Constructors: base then derived;  destructors: derived then base"],
  ["Initialiser list", "ClassName(int a) : x(a) { }  (needed for const and reference members)"]]],
 ["Overloading and polymorphism", [
  ["Function overloading", "Same name, different parameter list (compile-time polymorphism);  return type alone cannot differ"],
  ["Operator overloading", "operator+ etc.;  cannot overload  ::  .  .*  ?:  sizeof"],
  ["Virtual function", "virtual keyword gives run-time polymorphism through a base class pointer"],
  ["Pure virtual / abstract class", "virtual void f() = 0;  a class with one is abstract and cannot be instantiated"],
  ["Overriding vs overloading", "Overriding: same signature in a derived class;  overloading: different signature in the same scope"]]],
 ["Inheritance", [
  ["Types", "Single, multiple, multilevel, hierarchical, hybrid"],
  ["Mode of inheritance", "public keeps access levels;  protected makes public members protected;  private makes all private"],
  ["Diamond problem", "Solved in C++ with virtual base classes;  Java avoids it using interfaces"],
  ["Java keywords", "extends for classes, implements for interfaces, super calls the parent, final stops overriding"]]],
 ["Templates, exceptions, STL", [
  ["Function template", "template <class T> T max(T a, T b) { return (a > b) ? a : b; }"],
  ["Exception handling", "try { throw value; } catch (type e) { }  (Java also has finally)"],
  ["STL containers", "vector (dynamic array), list, deque, stack, queue, set, map;  iterators, algorithms sort, find"],
  ["Complexity", "vector index O(1), push_back amortised O(1);  map and set operations O(log n)"],
  ["File streams", "ifstream, ofstream, fstream;  open, close, eof"]]],
 ["Memory and Java basics", [
  ["Dynamic memory (C++)", "p = new int[n];  delete[] p;  every new needs a delete"],
  ["Java memory", "Objects on the heap, references on the stack;  garbage collector frees unused objects"],
  ["Pass by value, reference", "C++ & reference parameters;  Java passes object references by value"],
  ["Interface vs abstract class", "Interface: only abstract methods (and defaults);  abstract class can hold state and code"]]]
],
"abbr": [
 ["OOP", "object oriented programming"], ["OOPL", "object oriented programming language"], ["STL", "standard template library"], ["JVM / JRE / JDK", "Java virtual machine / runtime environment / development kit"],
 ["RTTI", "run-time type information"], ["ADT", "abstract data type"], ["UML", "unified modelling language"], ["IS-A / HAS-A", "inheritance / composition relationship"], ["API", "application programming interface"],
 ["GC", "garbage collector"], ["RAII", "resource acquisition is initialisation"], ["Ctor / Dtor", "constructor / destructor"], ["vtable", "table of virtual function pointers"], ["IDE", "integrated development environment"]
],
"units": [
 ["Object size (C++)", "—", "bytes", "—", "sum of non-static data members plus padding, plus a vptr (8 bytes) if virtual functions exist"],
 ["Empty class size", "—", "1 byte", "—", "gives each object a distinct address"],
 ["int (Java)", "—", "4 bytes", "—", "fixed on all platforms;  long 8 bytes, double 8 bytes, char 2 bytes"],
 ["boolean (Java)", "—", "true or false", "—", "C++ bool is 1 byte"],
 ["Time complexity", "O()", "big-O notation", "—", "growth rate, no physical unit"],
 ["Index", "i", "from 0", "—", "arrays and vectors start at 0"],
 ["Memory", "—", "byte, KB, MB", "—", "1 KB = 1024 bytes"]
],
"conv": [["1 byte", "8 bits"], ["Java char", "16-bit Unicode"], ["C++ char", "8-bit"], ["vptr", "8 bytes on 64-bit"], ["Java int max", "2 147 483 647"]]
}
