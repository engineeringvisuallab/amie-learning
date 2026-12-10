# Exam answer format example (AMIE 2026 Q3(c), 6 marks)
**Given:** A wire of 12 in is cut into two pieces; one bent into a circle, the other into a square.
**To find:** The length for the circle giving maximum and minimum total area.

**Solution:** Let the circle use x in. Then the square uses (12 - x) in.
Circle: x = 2*pi*r, so r = x/(2*pi); area = pi*r^2 = x^2/(4*pi).
Square: side = (12 - x)/4; area = (12 - x)^2/16.
Total area A = x^2/(4*pi) + (12 - x)^2/16,  0 <= x <= 12.

dA/dx = x/(2*pi) - (12 - x)/8.
For stationary point, dA/dx = 0:
x/(2*pi) = (12 - x)/8  =>  8x = 2*pi*(12 - x)  =>  x(8 + 2*pi) = 24*pi  =>  x = 12*pi/(pi + 4) ~ 5.28 in.
d2A/dx2 = 1/(2*pi) + 1/8 > 0, so A is MINIMUM at x = 12*pi/(pi + 4).
Minimum area = 36/(pi + 4) ~ 5.04 sq in.

Maximum (end points): A(0) = 144/16 = 9; A(12) = 144/(4*pi) ~ 11.46.
Since 11.46 > 9, maximum area occurs at x = 12.

**Answer:** Minimum area when circle wire = 12*pi/(pi + 4) ~ 5.28 in (about 5.04 sq in). Maximum area when the whole 12 in is used for the circle (about 11.46 sq in).
