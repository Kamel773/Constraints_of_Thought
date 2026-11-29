from cadquery import cq

# Create a new CadQuery script
result = cq.Workplane("XY").polygon(6, 0.61859).extrude(0.214286)

# Draw a smaller circle inside the hexagon
result = result.faces("<Z").workplane().circle(0.1607135).extrude(0.75025, combine=False)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")