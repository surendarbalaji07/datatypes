Python 3.14.4 (v3.14.4:23116f998f6, Apr  7 2026, 09:45:22) [Clang 17.0.0 (clang-1700.6.4.2)] on darwin
Enter "help" below or click "Help" above for more information.
#datatype converions
int(8)
8
float(8)
8.0
str(8)
'8'
complex(8)
(8+0j)
>>> bool(8)
True
>>> int(3.1)
3
>>> float(3.1)
3.1
>>> str(3.1)
'3.1'
>>> complex(3.1)
(3.1+0j)
>>> bool(3.1)9
SyntaxError: invalid syntax
>>> bool(3.1)
True
>>> #strinng
>>> int="suri"
>>> float("suri")
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    float("suri")
ValueError: could not convert string to float: 'suri'
>>> str("suri")
'suri'
>>> int("suri")
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    int("suri")
TypeError: 'str' object is not callable
>>> complex("suri")
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    complex("suri")
ValueError: complex() arg is a malformed string
>>> bool("suri")
True
>>> #complex
>>> int(4j)
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    int(4j)
TypeError: 'str' object is not callable
>>> float(3j)
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    float(3j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> int(3+4j)
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    int(3+4j)
TypeError: 'str' object is not callable
>>> complex(3+4j)
(3+4j)
>>> bool(3j)
True
>>> str("4j")
'4j'
>>> #boolian
>>> int(true)
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    int(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> float(true)
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    float(true)
NameError: name 'true' is not defined. Did you mean: 'True'?
