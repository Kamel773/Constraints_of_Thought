import cadquery as cq

# Cylinder dimensions
cyl_diam = 0.375
cyl_height = 0.691189
slice_length = 0.208765  # Chord length on the top

# Create base cylinder
cyl = cq.Workplane("XY").circle(cyl_diam/2).extrude(cyl_height)

# Calculate the angle for the chord on top
import math
r = cyl_diam/2
# The chord is parallel to x-axis; offset from center:
dx = slice_length / 2
# y-offset of chord from center: y = sqrt(r^2 - dx^2)
chord_y = math.sqrt(r**2 - dx**2)

# Define the cutting box (oversized for a clean cut)
cut_box = (
    cq.Workplane("XY")
    .box(cyl_diam*2, cyl_diam*2, cyl_height*2, centered=(True, True, False))
    .translate((0, -cyl_diam, -cyl_height/2))
)

# The cutting plane passes through:
# - Point 1: ( -dx, chord_y, cyl_height )  [on top]
# - Point 2: (  dx, chord_y, cyl_height )  [on top]
# - Point 3: ( -r, -r, 0 )                [on base]
# To get the correct angle, rotate the box for cutting:
# Calculate angle from horizontal (top) to the edge (base):
delta_z = cyl_height
# horizontal distance from (dx, chord_y) to (-r, -r)
delta_x = -r + dx
ndelta_y = -r - chord_y
import numpy as np
vec1 = np.array([0, 0, 1])
vec2 = np.array([delta_x, ndelta_y, -delta_z])
# Normal vector of the plane: cross product
plane_normal = np.cross([slice_length, 0, 0], [delta_x, ndelta_y, -delta_z])
plane_normal = plane_normal / np.linalg.norm(plane_normal)
# Find rotation axis (perpendicular to plane normal and global z)
rot_axis = np.cross([0,0,1], plane_normal)
rot_axis_norm = np.linalg.norm(rot_axis)
if rot_axis_norm > 1e-8:
    rot_axis = rot_axis / rot_axis_norm
    # Angle between z and plane normal
    angle = math.degrees(math.acos(np.clip(np.dot([0,0,1], plane_normal), -1.0, 1.0)))
    cut_box = cut_box.rotate((0,0,0), rot_axis.tolist(), angle)
else:
    # Already aligned
    pass

# Move the cut box to align the cutting plane with the desired chord on the top
cut_box = cut_box.translate((0, chord_y - cyl_diam, 0))

# Cut the cylinder
sliced = cyl.cut(cut_box)

# Optional: rotate for desired orientation (rotate so cut face is up)
sliced = sliced.rotate((0,0,0), (1,0,0), 180)

# Export STL
sliced.val().exportStl("ToT.stl")