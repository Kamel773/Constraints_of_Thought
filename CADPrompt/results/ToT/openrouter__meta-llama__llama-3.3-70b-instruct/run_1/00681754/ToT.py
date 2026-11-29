from cadquery import cq

# Create a new CadQuery object
result = cq.Workplane("XY").rect(1.09115, 1.5).extrude(0.361568)

# Create a sketch of a circle on the top face of the block
result = result.faces(">Z").workplane().circle(0.427203/2).extrude(0.271176)

# Export the result as an STL file
result.val().exportStl("ToT.stl")