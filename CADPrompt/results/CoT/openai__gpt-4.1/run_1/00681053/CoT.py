import cadquery as cq
import math

# Book parameters
length = 0.46077  # along page
width = 0.75     # along spine
thickness = 0.048077  # page thickness
open_angle_deg = 140  # obtuse angle between 'pages'

# Compute half angle for positioning
half_angle_rad = math.radians(open_angle_deg / 2)

# Create left 'page'
left = (
    cq.Workplane('XY')
    .box(length, width, thickness, centered=(True, True, False))
)

# Create right 'page' and rotate/translate it
# The hinge/spine is along the Y axis at Z=0
# We'll rotate each page by half the open angle in opposite directions around the Y axis
right = (
    cq.Workplane('XY')
    .box(length, width, thickness, centered=(True, True, False))
    .rotate((0,0,0), (0,1,0), -open_angle_deg)
)

# Shift both pages so their inside long edges meet at x=0 (the spine)
# The box is centered, so its inside edge is at x = -length/2 for left, x = +length/2 for right
# We need to shift left by +length/2 * (cos(half_angle_rad) - 1),
# and right by -length/2 * (cos(half_angle_rad) - 1),
# but since we're rotating both, we need to compute the correct x/y offsets

# We'll build each page at origin, rotate, then translate
page_offset = (length/2) * math.cos(math.radians(90 - open_angle_deg/2))
height_offset = (length/2) * math.sin(math.radians(90 - open_angle_deg/2))

left_page = (
    cq.Workplane('XY')
    .box(length, width, thickness, centered=(True, True, False))
    .rotate((0,0,0), (0,1,0), open_angle_deg/2)
    .translate((page_offset, 0, 0))
)

right_page = (
    cq.Workplane('XY')
    .box(length, width, thickness, centered=(True, True, False))
    .rotate((0,0,0), (0,1,0), -open_angle_deg/2)
    .translate((-page_offset, 0, 0))
)

# Combine both pages
book = left_page.union(right_page)

# Export STL
book.val().exportStl("CoT.stl")