import cadquery as cq
import math

# Parameters
cyl_diameter = 0.375
cyl_radius = cyl_diameter / 2
cyl_height = 0.691189
slice_top_length = 0.208765

# 1. Create the base cylinder
cyl = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# 2. Define the cutting plane
# We'll construct a large wedge-shaped solid to use as the cutter.
# The cutting plane passes through:
#   P1: (0, 0, 0)  (base center)
#   P2: (slice_top_length, 0, cyl_height)  (along +X at top)
#   P3: (cyl_radius, cyl_radius, 0)  (on the base, in +XY quadrant)
#
# To ensure the cutter is large enough, we'll extend points beyond the actual cylinder.
# Construct a polygon representing the cutting plane, then extrude it to form a halfspace.

# For the wedge, we'll make a sketch in the XZ plane, then extrude wide along Y
overshoot = cyl_radius * 2
p1 = (0, -overshoot)
p2 = (0, overshoot)
p3 = (slice_top_length, overshoot)
p4 = (slice_top_length, -overshoot)

# The wedge will be extruded from base (z=0) to top (z=cyl_height)
# The wedge covers the +X side (the side we want to keep)
wedge_2d = cq.Workplane("XZ").polyline([p1, p2, p3, p4]).close()
# Extrude along Y to create a large cutting solid
wedge = wedge_2d.extrude(2 * overshoot)

# 3. Use the wedge to split the cylinder, keeping the major portion
# Position wedge so its lower edge is at z=0, upper at z=cyl_height
# The wedge is already at the correct Z range, and covers the necessary X interval
# Center the wedge along Y to match the cylinder's center
wedge = wedge.translate((0, 0, 0))  # Already centered

# Intersect the cylinder with the wedge
sliced = cyl.intersect(wedge)

# 4. Rotate and position the result as desired
# Let's ensure the flat face is aligned with the YZ plane (X=constant)
# The cut face is already at an angle in X, so we can leave as is, or rotate as needed
# Center the object in Z (so base at -cyl_height/2, top at +cyl_height/2)
sliced = sliced.translate((0, 0, -cyl_height/2))

# Save the STL
sliced.val().exportStl("Const.stl")