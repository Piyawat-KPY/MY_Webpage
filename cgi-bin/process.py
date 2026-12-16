#!/usr/bin/env python3
import os
import sys
from urllib.parse import parse_qs

# อ่านค่าจากฟอร์ม
length = int(os.environ["CONTENT_LENGTH"])
data = parse_qs(sys.stdin.read(length))

x = int(data["x"][0])
y = int(data["y"][0])

# ส่งหน้าเว็บผลลัพธ์กลับไป
print("Content-Type: text/html; charset=utf-8")
print()
print(f"""
<h3>Result</h3>
<p>X: {x}</p>
<p>Y: {y}</p>
<p>X + Y: {x + y}</p>
<a href="/cgi.html">Back</a>
""")