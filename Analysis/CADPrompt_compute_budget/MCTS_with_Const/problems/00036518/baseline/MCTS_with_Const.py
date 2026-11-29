import cadquery as cq
import math

# Cylinder parameters
diameter = 0.375
radius = diameter / 2
height = 0.691189
slice_top_len = 0.208765

# 1. Create the full cylinder
cyl = cq.Workplane("XY").circle(radius).extrude(height)

# 2. Define the cutting wedge
# Cutting plane: starts at one edge of base, extends to a point "slice_top_len" along the top face perimeter,
# and angles down to the opposite base edge.

# Points on base circle (Z=0) and top circle (Z=height)
# We'll pick theta=0 as the starting edge on base, theta=pi as opposite edge

# Start point at base (edge 1)
theta0 = 0
x0 = radius * math.cos(theta0)
y0 = radius * math.sin(theta0)
z0 = 0

# End point at base (opposite edge)
theta1 = math.pi
x1 = radius * math.cos(theta1)
y1 = radius * math.sin(theta1)
z1 = 0

# On top face: move "slice_top_len" units along perimeter from x0/y0 at Z=height
circumference = math.pi * diameter
angle_len = slice_top_len / circumference * 2 * math.pi  # how many radians along perimeter
xt = radius * math.cos(theta0 + angle_len)
yt = radius * math.sin(theta0 + angle_len)
zt = height

# Now define a wedge (large enough to cut the cylinder)
# We'll create a box whose bottom face passes through (x0, y0, 0) and (x1, y1, 0),
# and whose top edge passes through (xt, yt, height). The box must be thick enough to completely intersect the cylinder.

# To define the cutting solid, make a triangular prism that starts from (x0, y0, 0), (x1, y1, 0), (xt, yt, height)
# and is extruded wide enough to cut the whole cylinder.

# For robustness, define a 2D triangle on the X,Y plane, then extrude it along Z, and use it as a cutting tool.

# Project the triangle to 2D (XY):
poly_pts = [
    (x0, y0),  # base edge 1
    (x1, y1),  # base edge 2
    (xt, yt)   # top face point
]

# Make the triangle, then extrude it extra wide (on both sides of Z) to guarantee intersection
# We'll extrude it symmetrically along Z to cover the cylinder
extrude_amt = height * 2

# Place the triangle at Z = -height/2 so that extrusion covers Z=0 to Z=height
cut_wedge = (
    cq.Workplane("XY")
    .polyline(poly_pts + [poly_pts[0]])
    .close()
    .extrude(extrude_amt, both=True)
)

# Position the wedge so the base of the triangle is at Z=0, top at Z=height
cut_wedge = cut_wedge.translate((0, 0, height/2))

# 3. Cut the cylinder
result = cyl.cut(cut_wedge)

# 4. Export
result.val().exportStl("MCTS_with_Const.stl")
