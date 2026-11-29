import cadquery as cq
import math

# Step 1: Define main cylinder parameters
main_diameter = 1.5
main_radius = main_diameter / 2
main_height = 0.1

# Step 3: Define hole parameters (step 2 comes after step 1)
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
hole_height = main_height + 0.2  # ensure through hole

# Step 2: Calculate offset for holes
padding = 0.041187
offset = (0.5 * main_diameter) - (0.5 * hole_diameter) - padding

# Step 1: Create main cylinder
main_cyl = cq.Workplane("XY").circle(main_radius).extrude(main_height)

# Step 4: Calculate positions for the four holes (square layout)
hole_positions = [
    ( offset,  offset),
    ( offset, -offset),
    (-offset,  offset),
    (-offset, -offset)
]

# Step 5: Cut holes
result = main_cyl
for (x, y) in hole_positions:
    result = result.faces(">Z").workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_diameter, hole_height)

# Step 6: Rotate by 45 degrees around Z axis (diagonal alignment)
result = result.rotate((0, 0, 0), (0, 0, 1), 45)

# Step 7: Rotate 90 degrees around Y axis
result = result.rotate((0, 0, 0), (0, 1, 0), 90)

# Step 8: Translate to center at origin (since rotations might offset origin vertically)
bb = result.val().BoundingBox()
center_x = (bb.xmax + bb.xmin)/2
center_y = (bb.ymax + bb.ymin)/2
center_z = (bb.zmax + bb.zmin)/2
result = result.translate((-center_x, -center_y, -center_z))

# Export as STL
result.val().exportStl("Const.stl")