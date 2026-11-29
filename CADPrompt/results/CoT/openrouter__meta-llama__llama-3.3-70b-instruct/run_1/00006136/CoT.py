from cadquery import cq

# Create a new CadQuery object
result = cq.Workplane("XY").rect(1.04094, 0.465517).extrude(0.75)

# Save the result to an STL file
result.val().exportStl("CoT.stl")