from cadquery import cq

# Create a cylinder with a specified diameter
result = (cq.Workplane("XY").circle(1.27949 / 2).extrude(10))

# Define the dimensions of the empty rectangle
rectangle = (cq.Workplane("XY").rect(0.787604, 0.506095).extrude(-1))

# Position the rectangle at the center of the cylinder
combined = result.faces("<Z").workplane().center(0, 0).rect(0.787604, 0.506095).extrude(-1)

# Combine the cylinder and rectangle to form the final object
final_object = result.union(combined)

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")