import cadquery as cq
import math

# Book parameters
page_length = 0.46077     # along 'spine' direction
page_width = 0.75         # across page
page_thickness = 0.048077 # thickness of each page
open_angle_deg = 140      # opening angle between pages
open_angle_rad = math.radians(open_angle_deg)

# Create the left page on XY plane, with 'spine' along X axis, bottom left at (0, 0)
left_page = (
    cq.Workplane("XY")
    .rect(page_length, page_width)
    .extrude(page_thickness)
)

# Create the right page
# The shared edge is along the X axis at Y = page_width/2 (centered)
# To rotate the right page, we rotate about the X axis passing through the 'spine' edge
# So, we:
#   - Move to the spine edge (Y=page_width/2, Z=0)
#   - Rotate about X axis by (open_angle_deg - 180)/2
#   - Draw the right page in the local frame, then transform

# The right page is rotated upward by half the open angle from the XY plane (since both pages are symmetric relative to the XY plane)
angle_offset = (180 - open_angle_deg)/2  # Each page opens by this much from flat
right_page_origin = (0, page_width/2, 0)
right_page = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .transformed(offset=right_page_origin, rotate=(angle_offset, 0, 0))
    .rect(page_length, page_width)
    .extrude(page_thickness)
)

# Move the right page back so that its spine edge overlaps with left page
# (transformed() handles this by building in the new local frame)

# Combine pages
book = left_page.union(right_page)

# Export as STL
book.val().exportStl("MCTS.stl")