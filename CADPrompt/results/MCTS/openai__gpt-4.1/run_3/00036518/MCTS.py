import cadquery as cq
import math

# Parameters
cyl_dia = 0.375
cyl_height = 0.691189
slice_top_length = 0.208765

# 1. Create the base cylinder
cyl = cq.Workplane("XY").circle(cyl_dia/2).extrude(cyl_height)

# 2. Define the angled cutting plane as a thin, large box (acts as a 'knife')
# Compute dimensions and position for the slicing box
box_length = cyl_dia * 2     # Large enough to fully intersect the cylinder
box_width = cyl_dia * 2      # Large enough
box_height = cyl_height * 2  # Tall enough

# The cutting plane should start at one edge of the base (say, -R,0,0),
# rise up to a point 0.208765 units from the opposite edge along the top.
# Let's define:
#   - base point A: (-R, 0, 0)
#   - top point B: (R - slice_top_length, 0, cyl_height)
# The plane passes through A and B and is vertical (in Y), so the box can be defined accordingly.
R = cyl_dia / 2

# Vector along X between the two points
dx = (R - slice_top_length) - (-R)  # = R - slice_top_length + R = 2R - slice_top_length

# The angle of the slicing plane with respect to the vertical (Z) in the XZ plane
# tan(theta) = dz / dx, dz = cyl_height
angle = math.degrees(math.atan2(cyl_height, dx))

# Position: center the box so that its cutting face passes through point A and B
# We'll place the box so that its lower edge is at (-R, 0, 0) and it extends along x
# To do this, first position the box so its bottom face aligns with the cylinder base
# Then translate in X so that the box's bottom left edge is at (-R, 0, 0)
# Then rotate about Y by -angle to align with the slicing plane

# Make the slicing box
slicer = (
    cq.Workplane("XY")
    .box(box_length, box_width, box_height, centered=(False, True, False))
    # Move the box so that its bottom face is at Z=0
    .translate((0, 0, 0))
    # Move left so left face is at x = -R
    .translate((-R, 0, 0))
    # Rotate about Y axis by -angle around the point (-R,0,0)
    .translate((R, 0, 0))
    .rotate((0,0,0), (0,1,0), -angle)
    .translate((-R, 0, 0))
)

# 3. Slice the cylinder: remove the portion intersected by the slicer
cyl_sliced = cyl.cut(slicer)

# 4. Optionally, reorient or move as needed (none specified, but let's align base at Z=0)
# (Already aligned)

# 5. Export
cyl_sliced.val().exportStl("MCTS.stl")