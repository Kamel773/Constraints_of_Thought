from cadquery import cq

# Create the outer cylinder
result = cq.Workplane('XY').circle(0.251911).extrude(0.75)

# Create the hollow space inside the cylinder
result = result.faces('>Z').workplane().circle(0.213158).cutBlind(-0.710526)

# Create the horizontal cylindrical rod
rod = cq.Workplane('XY').circle(0.029605).extrude(0.631579)

# Position the rod at the top of the cylinder
result = result.faces('>Z').workplane(-0.049342).union(rod)

# Export the result to an STL file
result.val().exportStl('ToT.stl')