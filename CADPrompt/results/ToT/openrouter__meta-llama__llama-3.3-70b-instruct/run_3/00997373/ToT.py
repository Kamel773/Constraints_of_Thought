from cadquery import cq

# Define the dimensions of the rectangular object
length = 1.5
width = 0.016304
height = 1.22283

diameter = 0.130435
hole_spacing = 0.195652
first_hole_position =0.433378

# Create the rectangular object
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Calculate the positions of the holes
hole_positions = [first_hole_position + i * hole_spacing for i in range(3)]

# Create the cylindrical holes
for position in hole_positions:
    result = result.faces("+Z").workplane().moveTo(position, width / 2).circle(diameter / 2).cutThruAll()

# Export the result as an STL file
result.val().exportStl("ToT.stl")