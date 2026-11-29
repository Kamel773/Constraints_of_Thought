import cadquery as cq
import math

# Step 1: Define the dimensions of a single 'page' rectangle
length = 0.46077  # along X (spine)
width = 0.75     # along Y (page width)
height = 0.048077 # extrusion (page thickness)

# Step 2: Create the base rectangles (sketches) for both 'pages'
# The hinge (spine) will be along the X axis

# Step 3: Set the open angle (obtuse, e.g. 150 degrees)
open_angle_deg = 150
open_angle_rad = math.radians(open_angle_deg)

# Step 4: Calculate the transformation for each page
# We'll hinge both at (0,0,0) and rotate each half around the X axis
# Left page: rotate by +((180 - open_angle)/2)
# Right page: rotate by -((180 - open_angle)/2)
half_angle = (180 - open_angle_deg) / 2
left_angle = half_angle
right_angle = -half_angle

# Step 5: Draw and extrude both rectangles, hinge at X axis
# Each rectangle is initially centered at (length/2, width/2, 0)
# We'll move them so the long edge (spine) sits on the X axis at Y=0

# Left page
left_sketch = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)
# Move so the long edge (spine) is along Y=0, centered at origin
left_page = (
    left_sketch
    .translate((0, width/2, 0))
    .rotate((0,0,0), (1,0,0), left_angle)
)

# Right page
right_sketch = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)
# Move so the long edge (spine) is along Y=0, centered at origin
right_page = (
    right_sketch
    .translate((0, width/2, 0))
    .rotate((0,0,0), (1,0,0), right_angle)
)

# Step 6: Fuse the two pages along the shared edge (the spine)
open_book = left_page.union(right_page)

# Step 7: Position the open book so the spine is centered at the origin and aligned with the X axis.
# Already satisfied by construction.

# Export
open_book.val().exportStl("Const.stl")