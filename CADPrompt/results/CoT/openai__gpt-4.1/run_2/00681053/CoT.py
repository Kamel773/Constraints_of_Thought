import cadquery as cq
import math

# Parameters
length = 0.46077  # Length of each 'page'
width = 0.75     # Width of each 'page'
height = 0.048077 # Thickness of each 'page'
angle_deg = 140   # The obtuse angle between pages (open book appearance)
half_angle = angle_deg / 2

# Create the left page
left_page = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Create the right page by rotating around the 'spine' edge
d = length / 2  # Distance from the origin to the center of each page

right_page = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    # Move to align the spine
    .translate((0, 0, 0))
    # Rotate around Y axis through the spine edge
    .rotate((0, 0, 0), (0, 1, 0), -(180 - angle_deg))
    # Move to the right so that the spines align
    .translate((length, 0, 0))
)

# Combine the two pages so their edges (spine) touch
book = (
    left_page
    .union(right_page)
)

# Export to STL
book.val().exportStl("CoT.stl")