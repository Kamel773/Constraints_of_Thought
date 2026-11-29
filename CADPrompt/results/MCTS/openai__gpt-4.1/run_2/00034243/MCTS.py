import cadquery as cq
import math

# Parameters
d_main = 1.5                # Main cylinder diameter
h_main = 0.1                # Main cylinder height
d_hole = 0.1124             # Hole diameter
padding = 0.041187          # Padding from edge

# Calculate the offset for the holes
r_main = d_main / 2
r_hole = d_hole / 2
offset = r_main - r_hole - padding

# Square layout positions before rotation (X, Y)
hole_positions = [
    ( offset,  offset),
    ( offset, -offset),
    (-offset,  offset),
    (-offset, -offset)
]

# Create the main cylinder
result = cq.Workplane("XY").circle(r_main).extrude(h_main)

# Cut the four holes (on the top face)
for (x, y) in hole_positions:
    result = result.faces("+Z").workplane(centerOption='CenterOfMass').pushPoints([(x, y)]).hole(d_hole)

# Rotate the configuration 45 degrees around Z to align the square of holes diagonally
result = result.rotate((0, 0, 0), (0, 0, 1), 45)

# Rotate the part 90 degrees around the Y-axis
result = result.rotate((0, 0, 0), (0, 1, 0), 90)

# Center the part in space: shift so Z goes from -h_main/2 to +h_main/2
result = result.translate((0, 0, -h_main/2))

# Export to STL
result.val().exportStl("MCTS.stl")