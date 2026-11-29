from cadquery import cq

# Create a new CadQuery assembly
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

# Create the cylindrical holes
holes = (
    cq.Workplane("XY")
    .pushPoint([first_hole_offset, width / 2])
    .hole(diameter, height)
    .pushPoint([first_hole_offset + hole_spacing, width / 2])
    .hole(diameter, height)
    .pushPoint([first_hole_offset + 2 * hole_spacing, width / 2])
    .hole(diameter, height)
)

# Combine the rectangular object and the holes
result = rect.cut(holes)

# Save the result as an STL file
result.val().exportStl("CoT.stl")