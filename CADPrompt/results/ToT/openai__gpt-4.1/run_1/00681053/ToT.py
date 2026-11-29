import cadquery as cq
import math

# Book parameters
length = 0.46077  # Each 'page' length
width = 0.75     # Book width (along spine)
height = 0.048077 # Book thickness

# Angle between 'pages' (open book, obtuse, e.g., 120 degrees)
open_angle_deg = 120
open_angle_rad = math.radians(open_angle_deg)
half_angle = (180 - open_angle_deg) / 2
half_angle_rad = math.radians(half_angle)

# Calculate offset for the second 'page'
# Both rectangles share the y=0 edge (the spine)
# The second rectangle is rotated around the y-axis

# Start with first 'page' at origin
book = cq.Workplane("XY").box(length, width, height, centered=(False, True, False))

# Position the second 'page'
# Place hinge at x=0, y=0 (the spine)
# Translate so hinge is at origin, rotate, then translate back
page2 = (cq.Workplane("XY")
    .box(length, width, height, centered=(False, True, False))
    .translate((0, 0, 0))    # Start at spine
    .rotate((0,0,0), (0,1,0), -open_angle_deg)  # Open by the desired angle
)

# Combine both pages
book = book.union(page2)

# Export
book.val().exportStl("ToT.stl")