import cadquery as cq
import math

diameter = 0.375
radius = diameter / 2
height = 0.691189
chord_length_top = 0.208765

# Angle corresponding to the chord at the top
theta = 2 * math.asin(chord_length_top / (2 * radius))

# Points on the base and top
x1 = radius
y1 = 0
x2 = radius * math.cos(theta)
y2 = radius * math.sin(theta)
x3 = -x1
y3 = -y1

# Define normal vector of cutting plane from the three points
v1 = (x2 - x1, y2 - y1, height)
v2 = (x3 - x1, y3 - y1, 0)

# Cross product for normal
n = (
    v1[1] * v2[2] - v1[2] * v2[1],
    v1[2] * v2[0] - v1[0] * v2[2],
    v1[0] * v2[1] - v1[1] * v2[0]
)
nlen = math.sqrt(n[0] ** 2 + n[1] ** 2 + n[2] ** 2)
if nlen == 0:
    n = (0, 0, 1)
else:
    n = (n[0] / nlen, n[1] / nlen, n[2] / nlen)

# Find rotation axis and angle to align box Z normal with n
# (Rotate Z=(0,0,1) to n)

# If n is parallel to Z, axis would be undefined; handle that
if abs(n[2] - 1) < 1e-6:
    axis = (1, 0, 0)
    angle = 0
elif abs(n[2] + 1) < 1e-6:
    axis = (1, 0, 0)
    angle = math.pi
else:
    axis = (-n[1], n[0], 0)
    axis_len = math.sqrt(axis[0] ** 2 + axis[1] ** 2 + axis[2] ** 2)
    axis = (axis[0] / axis_len, axis[1] / axis_len, axis[2] / axis_len)
    angle = math.acos(n[2])

# Cutting box
size = 1
# Remove unsupported 'center' argument
box = cq.Workplane('XY').box(size, size, size)

# Move box so one face passes through (x1, y1, 0)
shift = (
    x1 + 0.5 * size * n[0],
    y1 + 0.5 * size * n[1],
    0.5 * size * n[2]
)

# Rotate and translate box
if angle != 0:
    box = box.rotate((0, 0, 0), axis, math.degrees(angle))
box = box.translate(shift)

# Cylinder
cyl = cq.Workplane('XY').circle(radius).extrude(height)

# Cut box from cylinder
result = cyl.cut(box)

# Export STL
result.val().exportStl('CTP.stl')