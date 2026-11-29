import cadquery as cq
import math

diameter = 0.375
radius = diameter / 2
height = 0.691189
cut_length = 0.208765

# Step 1: Create base cylinder
cyl = cq.Workplane("XY").circle(radius).extrude(height)

# Step 2: Define and apply angled cutting plane
# The cutting plane starts at one edge of the base (let's use x = -radius, y = 0, z = 0), rises to a point along the top face (x = -radius + cut_length, y = 0, z = height), and finishes at the opposite edge of the base (x = radius, y = 0, z = 0).
# We'll create a large wedge to cut through the cylinder.
wedge_length = diameter * 2
wedge_width = diameter * 2
wedge_height = height * 2

# Create a 2D profile for the wedge on the XZ plane
wedge_profile = (
    cq.Workplane("XZ")
    .moveTo(-radius, 0)
    .lineTo(-radius + cut_length, height)
    .lineTo(radius, 0)
    .close()
)

# Extrude the wedge profile along Y to form the cutting solid
wedge = wedge_profile.extrude(wedge_width, both=True)

# Position the wedge so it fully covers the cylinder
wedge = wedge.translate((0, 0, 0))

# Subtract the wedge from the cylinder to create the slice
sliced = cyl.cut(wedge)

# Step 3: Rotate the object so the angled face is oriented upwards (about X axis)
# Find the angle of the cut in degrees
rise = height
run = cut_length
cut_angle_rad = math.atan2(rise, run)
cut_angle_deg = math.degrees(cut_angle_rad)
# Rotate about Y by -(90 - cut_angle_deg) to make the face "up"
final = sliced.rotate((0,0,0), (0,1,0), -(90 - cut_angle_deg))

final.val().exportStl("MCTS_with_CoT.stl")