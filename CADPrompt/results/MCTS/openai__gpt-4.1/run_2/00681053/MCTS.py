import cadquery as cq
import math

# Parameters for the 'pages'
length = 0.46077       # Length of each rectangle (page)
width = 0.75           # Width of each rectangle (page)
thickness = 0.048077   # Thickness of each page

# Angle between the pages (open book, obtuse angle, e.g., 120 degrees)
open_angle_deg = 120
open_angle_rad = math.radians(open_angle_deg)

# The shared spine edge is along the y-axis at x=0
# Create first page at the origin, lying flat in XY, with long edge along X, width along Y
page1 = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(thickness)
)

# Create the second page at the same position
# We'll rotate it around the shared long edge (x=0, y from -width/2 to width/2)
# Move workplane to the spine edge, then rotate and position
# The rotation axis is the line x=0, z=0, along y
spine_center = (0, 0, 0)

# Create second page (before rotation)
page2 = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(thickness)
)

# Move the second page so its spine aligns with x=0, then rotate about the spine
def rotate_about_spine(obj, angle_deg):
    # Move so that the left edge is at x=0 (as in page1)
    obj = obj.translate((0, 0, 0))
    # Rotate about y-axis at x=0, z=0 (the spine)
    return obj.rotate((0,0,0), (0,1,0), -angle_deg)

# For an open book, rotate the second page outward by (180 - open_angle_deg) degrees
page2_rotated = rotate_about_spine(
    page2,
    180 - open_angle_deg
)

# Combine the two pages
book = page1.union(page2_rotated)

# Export as STL
book.val().exportStl("MCTS.stl")