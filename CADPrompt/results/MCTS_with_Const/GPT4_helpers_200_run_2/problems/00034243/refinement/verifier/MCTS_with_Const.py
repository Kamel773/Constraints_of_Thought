import cadquery as cq
import math
# FAIL: Main cylinder has an extrusion height of 0.1 units: expected 0.1, measured [1.50035] (check: cylinder_height)
# The height and diameter were swapped in the original. Fix: main cylinder needs height=0.1, diameter=1.5.
# FAIL: All holes are through the main cylinder: expected True, measured False (check: through_hole)
# The holes must go all the way through, not partial.
# UNVERIFIED: All other requirements match the request per review; they are kept as implemented.

# Main cylinder parameters
main_diameter = 1.5
main_radius = main_diameter / 2
main_height = 0.1

# Hole parameters
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
padding = 0.041187

# Calculate offset for hole centers
offset = (main_radius) - (hole_radius) - padding

# Square layout before rotation
positions = [
    ( offset,  offset),
    (-offset,  offset),
    (-offset, -offset),
    ( offset, -offset)
]

# Create main cylinder (height along Z)
result = cq.Workplane("XY").circle(main_radius).extrude(main_height)

# Drill holes through the cylinder
for x, y in positions:
    # Place holes from top face, through all
    result = result.faces(">Z").workplane(centerOption="CenterOfMass").moveTo(x, y).hole(hole_diameter, main_height + 2*1e-3)
    # Use a slightly longer hole to ensure through feature

# Rotate the square of holes 45 deg about Z
result = result.rotate((0,0,0), (0,0,1), 45)

# Rotate 90 deg about Y
result = result.rotate((0,0,0), (0,1,0), 90)

# Center in 3D space (bounding box center to origin)
bb = result.val().BoundingBox()
center_x = (bb.xmax + bb.xmin) / 2
center_y = (bb.ymax + bb.ymin) / 2
center_z = (bb.zmax + bb.zmin) / 2
result = result.translate((-center_x, -center_y, -center_z))

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
