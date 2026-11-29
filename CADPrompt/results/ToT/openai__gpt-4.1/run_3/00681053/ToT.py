import cadquery as cq
import math

# Book parameters
length = 0.46077      # along the spine
width = 0.75          # width of each page
height = 0.048077     # thickness of each page
angle_deg = 130       # open angle between pages (obtuse)
angle_rad = math.radians(angle_deg)

# Create the left page (centered at origin, spine at y=0)
left_page = (
    cq.Workplane('XY')
    .box(length, width, height, centered=(True, False, False))
)

# Create the right page by rotating around the spine edge
# The spine edge is along the X axis at Y=0
right_page = (
    cq.Workplane('XY')
    .transformed(
        offset=(0, 0, 0),
        rotate=(0, 0, -(180-angle_deg))  # negative because we want to open to the right
    )
    .box(length, width, height, centered=(True, False, False))
)
# Move the right page so its spine aligns to the left page
# Since both are built with their spine at Y=0, no further translation is needed

# Combine the two pages
book = left_page.union(right_page)

# Export to STL
book.val().exportStl("ToT.stl")