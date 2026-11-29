from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 0.016304).extrude(1.22283)

# Define the position of the first hole
first_hole_position = 0.433378

# Define the distance between the centers of the holes
hole_distance = 0.195652

# Define the diameter and radius of the holes
hole_diameter = 0.130435
hole_radius = hole_diameter / 2

# Calculate the positions of the holes
hole_positions = [first_hole_position + i * hole_distance for i in range(3)]

# Create the holes
for position in hole_positions:
    result = result.faces("+Z").workplane().center(position, 0).circle(hole_radius).cutThruAll()

# Save the result to an STL file
result.val().exportStl("CoT.stl")