import cadquery as cq

# Dimensions
d_main = 1.5
h_main = 0.1
d_hole = 0.1124
padding = 0.041187

# Calculate offsets
r_main = d_main / 2
r_hole = d_hole / 2
offset = r_main - r_hole - padding

# Positions for the four holes in a square layout
hole_positions = [
    ( offset,  offset),
    ( offset, -offset),
    (-offset,  offset),
    (-offset, -offset)
]

# Create the main cylinder
result = cq.Workplane("XY").circle(r_main).extrude(h_main)

# Create holes
for x, y in hole_positions:
    result = result.faces("<Z").workplane().pushPoints([(x, y)]).hole(d_hole, h_main)

# Rotate the entire configuration by 45 degrees around Z
result = result.rotate((0,0,0), (0,0,1), 45)

# Rotate the part 90 degrees around the Y-axis
result = result.rotate((0,0,0), (0,1,0), 90)

# Center the part at the origin: shift by -h_main/2 along new X (was Z)
result = result.translate((-h_main/2, 0, 0))

# Export as STL
result.val().exportStl("CoT.stl")