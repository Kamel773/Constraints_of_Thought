import cadquery as cq
import math

# Parameters
t_length = 0.46077  # length of each page
width = 0.75       # width of each page
thickness = 0.048077  # thickness of each page
angle_deg = 140    # obtuse angle between pages (open book)
angle_rad = math.radians(angle_deg)

# Compute the shift to position the second page
# Both pages are joined at the spine
# The spine is along the Y-axis, with the origin as the hinge
# The first page lies flat (in X-Y), the second page is rotated about Y by the obtuse angle

# The second page is rotated by (180 - angle_deg) about Y to form an obtuse angle with the first
page1 = cq.Workplane("XY").box(t_length, width, thickness, centered=(False, True, False))

# The hinge (spine) edge is at x=0 for both pages
# The second page's local origin is at (0, 0, 0), so we rotate and move its body accordingly
# After rotation, the lower left corner of page2 should coincide with the lower left of page1 at (0, -width/2, 0)

# Create page 2
page2 = (
    cq.Workplane("XY")
    .box(t_length, width, thickness, centered=(False, True, False))
    # Move so that the spine lies at origin
    .rotate((0,0,0), (0,1,0), 180-angle_deg)
)

# Because CadQuery rotates about the global origin, we need to move page2 so its spine lines up with page1
# Compute the offset required to position page2's spine at origin after rotation
# After rotation, the point (0, 0, 0) stays at (0,0,0), so we just need to combine the two pages

# Combine pages
open_book = page1.union(page2)

# Export
open_book.val().exportStl("CoT_RS.stl")
