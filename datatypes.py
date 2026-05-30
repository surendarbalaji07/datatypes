Python 3.14.4 (v3.14.4:23116f998f6, Apr  7 2026, 09:45:22) [Clang 17.0.0 (clang-1700.6.4.2)] on darwin
Enter "help" below or click "Help" above for more information.
>>> #data types
>>> a=3
>>> type(a)
<class 'int'>
>>> a=3.14
>>> type(a)
<class 'float'>
>>> a=3j
>>> type(a)
<class 'complex'>
>>> a=true
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    a=true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> a="suri"
>>> type(a)
<class 'str'>
>>> a='''suri'''
>>> type(a)
<class 'str'>
>>> a='suri'
>>> type(a)
<class 'str'>
>>> a=True
>>> type(a)
<class 'bool'>
>>> a=False
>>> type(a)
<class 'bool'>
