from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY').rect(1.09115, 1.5).extrude(0.361568)

# Create a cylinder on top of the block
result = (result.faces('>Z').workplane().circle(0.427203/2).extrude(0.271176))

# Save the result to an STL file
result.val().exportStl('CoT_RS.stl')