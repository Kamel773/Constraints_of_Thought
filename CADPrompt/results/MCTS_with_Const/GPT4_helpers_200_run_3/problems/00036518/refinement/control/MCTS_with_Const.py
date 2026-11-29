import cadquery as cq
import math

# Parameters
cyl_dia = 0.375
cyl_rad = cyl_dia / 2
cyl_height = 0.691189
slice_top_len = 0.208765

# Create base cylinder
cylinder = cq.Workplane("XY").circle(cyl_rad).extrude(cyl_height)

# Calculate the angular span corresponding to the slice length on the top face
# arc_length = r * angle => angle = arc_length / r
slice_theta = slice_top_len / cyl_rad  # radians

# Define three points: p1 at base x=+R, p2 at top, offset by arc along top edge, p3 at base x=-R
# We'll define the cutting plane by these points
x1, y1, z1 = cyl_rad, 0, 0  # base, rightmost
x2 = cyl_rad * math.cos(slice_theta)
y2 = cyl_rad * math.sin(slice_theta)
z2 = cyl_height  # top, offset by slice_top_len along arc
x3, y3, z3 = -cyl_rad, 0, 0  # base, leftmost

# Build a large cutting wedge using an extruded polygon defined by these three points and a fourth below the base for thickness
overshoot = cyl_dia * 2
cut_profile = [
    (x1, y1),
    (x2, y2),
    (x3, y3),
    (x3, y3 - overshoot)
]

# Extrude the wedge up (Z direction) past the top of the cylinder, so it completely intersects
wedge = (
    cq.Workplane("XY")
    .polyline(cut_profile)
    .close()
    .extrude(cyl_height + overshoot, both=False)
)

# Position the wedge so it starts below the cylinder base
wedge = wedge.translate((0, 0, -overshoot/2))

# The wedge removes approximately one-third of the cylinder (by the chosen arc length)
result = cylinder.cut(wedge)

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
