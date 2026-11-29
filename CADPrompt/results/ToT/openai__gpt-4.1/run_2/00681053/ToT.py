import cadquery as cq
import math

# Book parameters
length = 0.46077  # Length of each page
width = 0.75     # Width of each page
thickness = 0.048077  # Thickness (height) of each page
spine_angle_deg = 140  # Angle between the 'pages' (open book)

# Calculations
spine_angle_rad = math.radians(spine_angle_deg)
half_thickness = thickness / 2

# Create left page
left_page = (
    cq.Workplane("XY")
    .box(length, width, thickness)
    .translate((length/2, 0, half_thickness))
)

# Create right page
# The right page is rotated around the 'spine' (Y axis at x=0)
right_page = (
    cq.Workplane("XY")
    .box(length, width, thickness)
    # Move local origin to the spine, ready to rotate
    .translate((length/2, 0, half_thickness))
    # Rotate around Y axis to open the book
    .rotate((0,0,0), (0,1,0), 180-spine_angle_deg)
)

# Combine both pages
book = left_page.union(right_page)

# Export
book.val().exportStl("ToT.stl")