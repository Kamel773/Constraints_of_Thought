from cadquery import cq

# Define the dimensions of the rectangular base plate
length = 1.5
width = 0.016304
height = 1.22283

# Define the diameter of the cylindrical holes
hole_diameter = 0.130435

# Define the spacing between the centers of the cylindrical holes
hole_spacing = 0.195652

# Define the position of the first hole along the length of the rectangle
first_hole_position = 0.433378

# Create the rectangular base plate
rectangle = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the cylindrical holes
holes = [
    cq.Workplane("XY").circle(hole_diameter / 2).extrude(height).translate([first_hole_position + i * hole_spacing, width / 2, 0]) 
    for i in range(3)
]

# Combine the rectangular base with the cylindrical holes using Boolean subtraction
result = rectangle.cut(cq.Compound.makeCompound([hole.val() for hole in holes]))

# Export the result as an STL file
result.val().exportStl("Const.stl")