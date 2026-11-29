from cadquery import cq

# Create a sketch of a circle with a diameter of 1.5 units to serve as the base of the cylinder.
result = cq.Workplane('XY').circle(0.75).extrude(0.375)

# Create a smaller circular sketch with a diameter of 0.237219 units, positioned at the center of the cylinder's base, to define the cutout area.
result = result.faces('>Z').workplane().circle(0.1186095).cutThruAll()

# Save the output as an STL file
result.val().exportStl("MCTS.stl")