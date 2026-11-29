# CadQuery script to model an open book as two extruded rectangles at an obtuse angle
import cadquery as cq
import math

# Step 1: Define dimensions
length = 0.46077  # along X (long edge)
width = 0.75     # along Y
height = 0.048077  # along Z (page thickness)

# Step 5: Define opening angle between pages (e.g., 140 degrees)
open_angle_deg = 140
open_angle_rad = math.radians(open_angle_deg)
half_angle_rad = open_angle_rad / 2

# Step 2 & 3: Create left (box1) and right (box2) pages at the origin
# We'll model each page with its spine edge at (0, -width/2, 0) to (0, width/2, 0), and the rest extending in X
# We shift each page so its spine sits on X=0, then rotate about this edge

# Define the spine axis (Y-axis at X=0, Z=0)
spine_origin = (0, 0, 0)
spine_dir = (0, 1, 0)

# Create box1 (left page):
# Initially, its lower spine edge is at X=0, Y=-width/2, Z=0.
# So, we create the box centered on (length/2, 0, height/2), then shift back to put the spine edge at X=0, Z=0.
box1 = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(False, True, False))
    .translate((0, 0, 0))  # base at Z=0
    .translate((0, 0, 0))  # already at base
    .rotate((0, 0, 0), (0, 1, 0), -open_angle_deg/2)
)

# Create box2 (right page):
# Same logic, but rotate +open_angle_deg/2
box2 = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(False, True, False))
    .translate((0, 0, 0))
    .rotate((0, 0, 0), (0, 1, 0), open_angle_deg/2)
)

# Step 4,5,6: Align and position the two boxes so the only intersection is the shared long edge (the 'spine'),
# and the spine lies along the Y-axis. Both are already built with their spine at X=0. No further translation needed.

# Step 7: Union the two pages, ensuring symmetry about the YZ plane
book = box1.union(box2)

# Export the result
book.val().exportStl("Const.stl")