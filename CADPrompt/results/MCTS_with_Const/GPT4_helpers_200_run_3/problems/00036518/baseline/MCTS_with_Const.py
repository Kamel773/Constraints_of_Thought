import cadquery as cq
import math

# Parameters
cyl_dia = 0.375
cyl_rad = cyl_dia / 2
cyl_height = 0.691189
slice_top_len = 0.208765

# Create base cylinder
cylinder = cq.Workplane("XY").circle(cyl_rad).extrude(cyl_height)

# Calculate points for slicing wedge
# The plane starts at base (x1, y1, z1), goes to (x2, y2, z2) at the top, then to (x3, y3, z3) opposite base edge
# We'll use the X axis for the slice direction
x1, y1, z1 = cyl_rad, 0, 0  # base edge (rightmost point)
x2, y2, z2 = cyl_rad - slice_top_len, 0, cyl_height  # top face, offset by slice_top_len
x3, y3, z3 = -cyl_rad, 0, 0  # opposite base edge (leftmost point)

# Define a large rectangular prism as cutting tool (wedge)
# Make the wedge larger than the cylinder to ensure complete cut
wedge_length = cyl_dia * 2
wedge_width = cyl_dia * 2
wedge_height = cyl_height * 2

# Position the wedge so that one edge matches (x1, y1, z1) to (x2, y2, z2), and the other to (x3, y3, z3)
# We'll construct the wedge as a box, then rotate it to form the angled plane
# Center of the box is at ((x1 + x2 + x3)/3, 0, cyl_height/2)
wedge = (
    cq.Workplane("XY")
    .box(wedge_length, wedge_width, wedge_height, centered=(True, True, False))
    .translate(((x1 + x2 + x3)/3, 0, 0))
)

# Calculate angle for rotation
# The direction vector from (x1, z1) to (x2, z2) defines the cut angle in XZ plane
vec_x = x2 - x1
vec_z = z2 - z1
cut_angle_rad = math.atan2(vec_z, vec_x)
cut_angle_deg = math.degrees(cut_angle_rad)

# Rotate the wedge about Y axis by the negative of this angle
wedge = wedge.rotate((0,0,0), (0,1,0), -cut_angle_deg)

# Move wedge so its cutting edge aligns with (x1, y1, z1)
wedge = wedge.translate((x1, 0, 0))

# Subtract the wedge from the cylinder to create the sliced shape
result = cylinder.cut(wedge)

# Optional: rotate so the base is flat on XY after the slice (if needed)
# Here, the base remains on XY plane

# Export to STL
result.val().exportStl("MCTS_with_Const.stl")
