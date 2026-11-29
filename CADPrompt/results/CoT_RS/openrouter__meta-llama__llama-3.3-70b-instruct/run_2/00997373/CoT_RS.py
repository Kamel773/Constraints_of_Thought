from cadquery import cq

# Define the dimensions of the rectangular object
length = 1.5
width = 0.016304
height = 1.22283

diameter = 0.130435
hole_spacing = 0.195652
first_hole_offset = 0.433378

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Define the positions of the cylindrical holes
hole_positions = [
    (first_hole_offset, width / 2, height / 2),
    (first_hole_offset + hole_spacing, width / 2, height / 2),
    (first_hole_offset + 2 * hole_spacing, width / 2, height / 2)
]

# Create the cylindrical holes
for position in hole_positions:
    result = result.faces("+Z").workplane().hole(diameter / 2)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")