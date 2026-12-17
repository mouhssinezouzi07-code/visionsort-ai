# VisionSort AI — Mouhssine's Cheat Sheet
Only patterns you have actually used. Updated by Zouzi each session.

## Python structure (every program)
```python
# 1. imports (tools)
import cv2

# 2. settings / constants
CAMERA = 0

# 3. functions (small jobs)
def main():
    print("hello")

# 4. start
if __name__ == "__main__":
    main()
```

## C -> Python
| C | Python |
|---|---|
| `int x = 5;` | `x = 5` |
| `printf("%d", x);` | `print(x)` |
| `if (x > 0) { }` | `if x > 0:` + indent |
| `for (i=0;i<10;i++)` | `for i in range(10):` |
| `while (x) { }` | `while x:` + indent |
| `int add(int a,int b){return a+b;}` | `def add(a, b): return a + b` |
| `// comment` | `# comment` |
| `&&` `||` `!` | `and` `or` `not` |

## Terminal
```
python --version
pip install opencv-python numpy
python src/level1_color_detect.py
```
