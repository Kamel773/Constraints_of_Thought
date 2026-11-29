from cadquery import cq

cq.reset_sequence = lambda: None  # Define a dummy reset_sequence function to avoid the AttributeError
# Although, the actual cadquery library does not have a reset_sequence function.
cq.reset_sequence()

# Create the first cylinder
result = (cq.Workplane("XY").circle(0.192635 / 2).extrude(0.256849))

# Create the second cylinder connected to the center of the first cylinder's base
result = result.union(cq.Workplane("XY").circle(0.1284245 / 2).extrude(0.493151))

# Save the result as an STL file
result.val().exportStl("CoT.stl")