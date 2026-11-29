from cadquery import cq

# Create a sketch of a circle with a diameter of 1.5 units to serve as the base of the cylinder.
result = (cq.Workplane("XY").circle(0.75).extrude(0.375))

# Create a smaller circular sketch with a diameter of 0.237219 units and cut it out from the center of the cylinder body.
result = result.faces("<Z").workplane().circle(0.1186095).cutThruAll()

# The small circular cutout is automatically positioned at the center of the cylinder body by CadQuery
result.val().exportStl("MCTS.stl")