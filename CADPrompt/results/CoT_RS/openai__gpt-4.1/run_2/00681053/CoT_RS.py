import cadquery as cq
import math

# Parameters
length = 0.46077    # Length of each page (along the spine)
width = 0.75        # Width of each page
thickness = 0.048077 # Thickness of each page
angle_deg = 140      # Opening angle of the book (obtuse)
angle_rad = math.radians(angle_deg)

# The two rectangles will be extruded from a common spine edge
# The spine is at y = 0, x = 0. We'll build each 'page' from this edge.
half_angle = angle_rad / 2  # Half the opening angle

# Create left page
left_page = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .rect(length, width)
    .extrude(thickness)
    .translate((0, width / 2, 0))   # Move so spine is at y=0
    .rotate((0,0,0), (0,0,1), 90 - (angle_deg / 2))
)

# Create right page
right_page = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .rect(length, width)
    .extrude(thickness)
    .translate((0, width / 2, 0))   # Move so spine is at y=0
    .rotate((0,0,0), (0,0,1), -90 + (angle_deg / 2))
)

# Combine both pages
book = left_page.union(right_page)

# Export
book.val().exportStl("CoT_RS.stl")