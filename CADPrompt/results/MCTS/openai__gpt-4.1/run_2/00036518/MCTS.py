import cadquery as cq
from math import atan2, degrees, pi

# Parameters
diameter = 0.375
radius = diameter / 2
height = 0.691189
slice_length_top = 0.208765

# Step 1: Create the main solid cylinder
cyl = cq.Workplane("XY").circle(radius).extrude(height)

# Step 2: Create the angled cutting box (large enough to fully intersect the cylinder)
# The cutting plane starts at a point on the base edge (let's pick X = -radius, Y = 0, Z = 0),
# goes to a point X = -radius + slice_length_top, Y = 0, Z = height along the top face,
# and then slants back down to the opposite side at the base (X = radius, Y = 0, Z = 0).

# To define the cutting solid, we'll make a large box and rotate it so its face matches the desired cutting plane.
# Calculate the angle of the slicing plane with respect to the vertical axis:
dx = slice_length_top
# The vertical difference is the full cylinder height
angle_rad = atan2(height, dx)
angle_deg = degrees(angle_rad)

# The cutting box needs to be long enough to cover the whole cylinder
box_length = diameter * 2
box_width = diameter * 2
box_height = height * 2

# We position the box so that its lower face matches the cutting plane.
# The box is initially centered at (0,0, height/2). We move it so the lower face is at Z=0,
# then rotate it about Y axis so that the lower face matches the cutting plane.

# Create the cutting box, rotate it, and position it so that its lower edge at (-(radius), 0, 0) and upper edge at (-(radius)+slice_length_top, 0, height)
cut_box = (
    cq.Workplane("XY")
    .box(box_length, box_width, box_height, centered=(False, True, False))
    # Move box so its lower X=0 face is at X= -radius, Z=0
    .translate(( -radius, 0, 0))
    # Rotate about Y so lower edge remains at Z=0, upper edge at Z=height after rotation
    .rotate((0,0,0), (0,1,0), -angle_deg)
)

# Step 3: Cut the cylinder
# Remove the portion of the cylinder that lies within the cut_box
result = cyl.cut(cut_box)

# (Optional) Rotate the final object for proper orientation if needed
# Here, ensure the base is on the XY plane
final_obj = result

# Export as STL
final_obj.val().exportStl("MCTS.stl")