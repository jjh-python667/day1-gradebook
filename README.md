# day1-gradebook

Minimal zero-dependency Python `Gradebook` exercise with full `unittest` coverage.

## Quickstart

```powershell
py -3 -B -m unittest discover -v
```

```python
from gradebook import Gradebook

gb = Gradebook()
gb.add_student("Alice")
gb.add_grade("Alice", 92)
gb.add_grade("Alice", 88.5)
print(gb.get_average("Alice"))       # 90.25
print(gb.get_class_average())        # 90.25
```
