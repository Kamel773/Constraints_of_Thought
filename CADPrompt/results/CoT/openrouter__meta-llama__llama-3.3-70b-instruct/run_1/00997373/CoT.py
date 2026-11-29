from cadquery import cq

# Create a new CadQuery object
result = cq.Workplane("XY")

# Define the dimensions of the rectangular object
length = 1.5
width = 0.016304
height = 1.22283

diameter = 0.130435
hole_spacing = 0.195652
first_hole_offset = 0.433378

# Create the rectangular object
rect = result.rect(length, width).extrude(height)

# Calculate the positions of the holes
hole_positions = []
for i in range(3):
    x = first_hole_offset + i * hole_spacing
    y = width / 2
    z = height / 2
    hole_positions.append((x, y, z))

# Create the cylindrical holes
holes = []
for position in hole_positions:
    hole = cq.Workplane("XY").circle(diameter/2).extrude(height)
    hole = hole.translate((position[0], position[1] - diameter/2, position[2] - height/2))
    holes.append(hole)

# Subtract the holes from the rectangular object
result = rect
for hole in holes:
    result = result.cut(hole)

# Save the result as an STL file
result.val().exportStl("CoT.stl")