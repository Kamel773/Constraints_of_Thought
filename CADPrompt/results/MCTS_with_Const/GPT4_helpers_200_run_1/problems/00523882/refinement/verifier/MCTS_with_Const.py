import cadquery as cq

# Dimensions for first trapezoidal prism
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

# Dimensions for second trapezoidal prism
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

def make_right_trapezoid(wp, base_length, top_length, height):
    # Right trapezoid with base at y=0, top at y=height, right sides aligned
    x0 = 0
    x1 = base_length
    x2 = x1 - (base_length - top_length)
    x3 = x0
    pts = [
        (x0, 0),
        (x1, 0),
        (x2, height),
        (x3, height)
    ]
    return wp.polyline(pts).close()

# First prism (trapezoid base centered at Z=0)
prism1 = make_right_trapezoid(cq.Workplane("XY"), base1, top1, height1).extrude(width1)

# Second prism (trapezoid base)
prism2 = make_right_trapezoid(cq.Workplane("XY"), base2, top2, height2).extrude(width2)

# Align the second prism to the right face of the first prism
# The right face of prism1 is at x=base1, spanning y=0 to y=height1, and z=0 to z=width1
# Place the base (y=0) of prism2 flush with the right face of prism1
# and its extrusion along z flush to the side of prism1
# Since width2 < width1, align prism2's z=0 to prism1's z=0 (front faces)

# Calculate translation
x_shift = base1  # place second trapezoid's left at first's right face
z_shift = 0  # both start at z=0

# To make the bottom faces coplanar (y=0), and extrusions flush
prism2_moved = prism2.translate((x_shift, 0, 0))

# Union the two prisms
result = prism1.union(prism2_moved)

result.val().exportStl("MCTS_with_Const.stl")
