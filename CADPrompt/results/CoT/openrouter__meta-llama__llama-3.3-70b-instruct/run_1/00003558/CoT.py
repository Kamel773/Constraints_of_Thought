from cadquery import cq

# Create a rectangular prism
result = cq.Workplane("XY").rect(0.59437, 0.44577).extrude(0.37148)

# Save the result as an STL file
result.val().exportStl("CoT.stl")