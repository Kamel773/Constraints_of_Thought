import cadquery as cq
import math

# Book page dimensions
page_length = 0.46077  # along X
page_width = 0.75      # along Y
page_thickness = 0.048077  # along Z

# Angle between the two rectangles (open book angle, obtuse)
open_angle_deg = 140  # 140 degrees between the pages
open_angle_rad = math.radians(open_angle_deg)

# Calculate rotation for each page around the 'spine' (Y axis)
page1_angle = (180 - open_angle_deg) / 2
page2_angle = -(180 - open_angle_deg) / 2

# Create first page (rectangle)
page1 = (
    cq.Workplane('XY')
    .box(page_length, page_width, page_thickness, centered=(False, True, False))
)

# Create second page, rotated around the spine edge
# The spine edge is at x=0, so create second rectangle at origin, then rotate and translate
page2 = (
    cq.Workplane('XY')
    .box(page_length, page_width, page_thickness, centered=(False, True, False))
    # Rotate around Y axis through the spine (x=0)
    .rotate((0,0,0), (0,1,0), open_angle_deg)
)

# Combine the two pages at their spine (x=0)
book = page1.union(page2)

# Export the result
book.val().exportStl("CoT.stl")