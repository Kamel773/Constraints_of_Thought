import cadquery as cq

# Parameters
diameter_main = 1.5
height_main = 0.1
diameter_hole = 0.1124
padding = 0.041187

radius_main = diameter_main / 2
radius_hole = diameter_hole / 2

# Calculate offset for holes
hole_offset = radius_main - radius_hole - padding

# Square layout: 4 positions
hole_positions = [
    ( hole_offset,  hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset),
    ( hole_offset, -hole_offset)
]

# Create main cylinder
part = cq.Workplane("XY").circle(radius_main).extrude(height_main)

# Drill 4 holes
for (x, y) in hole_positions:
    part = part.faces("<Z").workplane().pushPoints([(x, y)]).hole(diameter_hole, height_main + 0.01)

# Rotate square of holes by 45 deg (about Z)
part = part.rotate((0,0,0), (0,0,1), 45)

# Rotate part 90 deg around Y-axis
part = part.rotate((0,0,0), (0,1,0), 90)

# Center the part in 3D space: After Y-rotation, the object is aligned along X, so we shift -height_main/2 in X
offset = -height_main / 2
part = part.translate((offset, 0, 0))

# Export as STL
part.val().exportStl("CoT_RS.stl")