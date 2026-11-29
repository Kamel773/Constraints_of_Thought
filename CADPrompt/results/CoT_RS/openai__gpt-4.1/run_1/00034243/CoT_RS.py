import cadquery as cq

# Parameters
diameter_main = 1.5
height_main = 0.1
diameter_hole = 0.1124
padding = 0.041187
radius_main = diameter_main / 2.0
radius_hole = diameter_hole / 2.0

# Calculate offset for holes (from center to each hole)
offset = (radius_main - radius_hole - padding)

# Positions for the four holes in a square, centered at origin
hole_positions = [
    ( offset,  offset),
    (-offset,  offset),
    (-offset, -offset),
    ( offset, -offset)
]

# Create the main cylinder
result = cq.Workplane("XY").circle(diameter_main / 2.0).extrude(height_main)

# Cut the four holes
for pos in hole_positions:
    result = result.faces("<Z").workplane().center(pos[0], pos[1]).hole(diameter_hole, height_main + 0.01)

# Rotate the hole pattern by 45 degrees (about Z axis)
result = result.rotate((0,0,0), (0,0,1), 45)

# Rotate the entire part 90 degrees around Y axis
result = result.rotate((0,0,0), (0,1,0), 90)

# Center the part in 3D space:
# The part's origin is at the base center. After rotation around Y, the cylindrical axis is now along X.
# We'll move it so its center is at the origin (shift by -height_main/2 along X)
result = result.translate((-height_main/2, 0, 0))

# Export to STL
result.val().exportStl("CoT_RS.stl")
