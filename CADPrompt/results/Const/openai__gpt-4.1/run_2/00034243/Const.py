import cadquery as cq
import math

# Parameters
main_diameter = 1.5
main_radius = main_diameter / 2.0
main_height = 0.1
hole_diameter = 0.1124
hole_radius = hole_diameter / 2.0
hole_height = main_height  # Through hole
padding = 0.041187

# Step 2: Calculate offset
offset = main_radius - hole_radius - padding

# Step 1: Create main cylinder
part = cq.Workplane("XY").circle(main_radius).extrude(main_height)

# Step 3/4: Positions for holes (square pattern, centered)
hole_centers = [
    ( offset,  offset),
    (-offset,  offset),
    (-offset, -offset),
    ( offset, -offset)
]

# Step 5: Cut holes
for (x, y) in hole_centers:
    part = part.faces('>Z').workplane().center(x, y).hole(hole_diameter, depth=main_height)

# Step 6: Rotate 45 degrees around Z to make square pattern diagonal
part = part.rotate((0, 0, 0), (0, 0, 1), 45)

# Step 7: Rotate 90 degrees around Y axis
part = part.rotate((0, 0, 0), (0, 1, 0), 90)

# Step 8: Center the part at the global origin (centroid at 0,0,0)
com = part.val().Center()
part = part.translate((-com.x, -com.y, -com.z))

# Export as STL
part.val().exportStl("Const.stl")