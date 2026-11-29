import cadquery as cq
import math

# Step 1: Create the main cylinder
main_diameter = 1.5
main_height = 0.1
main_radius = main_diameter / 2

main_cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(main_radius)
    .extrude(main_height)
)

# Step 2: Define the small hole diameter
hole_diameter = 0.1124
hole_radius = hole_diameter / 2

# Step 3: Calculate the offset for hole positions
padding = 0.041187
offset = (main_radius) - (hole_radius) - padding

# Step 4: Position four holes in a square layout
hole_positions = [
    (offset,  offset),
    (offset, -offset),
    (-offset,  offset),
    (-offset, -offset)
]

# Step 5: Cut the holes
result = main_cylinder
for (x, y) in hole_positions:
    result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([(x, y)]).hole(hole_diameter, main_height+0.01)

# Step 6: Rotate 45 degrees around Z axis
result = result.rotate((0, 0, 0), (0, 0, 1), 45)

# Step 7: Rotate 90 degrees around Y axis
result = result.rotate((0, 0, 0), (0, 1, 0), 90)

# Step 8: Center the part in 3D space (align the part's center at global origin)
# After rotations, the bounding box may have shifted, so recenter
bbox = result.val().BoundingBox()
x_center = (bbox.xmax + bbox.xmin) / 2
y_center = (bbox.ymax + bbox.ymin) / 2
z_center = (bbox.zmax + bbox.zmin) / 2
result = result.translate((-x_center, -y_center, -z_center))

# Export the STL
result.val().exportStl("Const.stl")