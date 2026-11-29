from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane('XY').rect(0.21429, 0.75).extrude(0.21429)

# Create two cylindrical holes
result = result.faces('+Z').workplane().center(0.048699, 0.375 - 0.05371/2).circle(0.05371/2).cutThruAll()
result = result.faces('+Z').workplane().center(0.21429 - 0.048699, 0.375 - 0.05371/2).circle(0.05371/2).cutThruAll()

# Export the result to an STL file
result.val().exportStl('CoT_RS.stl')