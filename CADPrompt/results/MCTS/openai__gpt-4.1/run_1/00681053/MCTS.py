import cadquery as cq
import math

# Dimensions
page_length = 0.46077  # long edge
page_width = 0.75      # short edge
page_thickness = 0.048077

# Angle between pages (open book obtuse angle)
# Let's use 120 degrees between the pages (60 deg from flat)
open_angle_deg = 120
open_angle_rad = math.radians(open_angle_deg)

# Origin is at the spine (shared long edge)
# Create left page (unrotated)
left_page = (
    cq.Workplane("XY")
    .rect(page_length, page_width)
    .extrude(page_thickness)
)

# Create right page, initially adjacent in XY, then rotate about shared long edge
# The shared edge is along Y axis at X=0.5*page_length
right_page = (
    cq.Workplane("XY")
    .transformed(offset=(page_length, 0, 0))  # Move so the left edge touches the spine
    .rect(page_length, page_width)
    .extrude(page_thickness)
)

# Now rotate the right page about the spine (Y axis at X=0.5*page_length)
# The spine is at X=0.5*page_length, so rotate around that axis
# The center of the right page is at (page_length/2 + page_length, 0, page_thickness/2)
# Move right page so that its left edge coincides with the spine (X=0.5*page_length)
# The rotation axis passes through (page_length/2, 0, 0)
rotation_axis = (0, 1, 0)
rotation_origin = (page_length/2, 0, 0)

right_page_rotated = (
    right_page
    .translate((-page_length/2, 0, 0))  # Move left edge to X=page_length/2
    .rotateAboutCenter(rotation_axis, -open_angle_deg)
    .translate((page_length/2, 0, 0))   # Move back
)

# Combine both pages
open_book = left_page.union(right_page_rotated)

# Export as STL
open_book.val().exportStl("MCTS.stl")