from cadquery import cq

# Create a sketch of a circle with a diameter of 0.567213 units
result = (cq.Workplane("XY").circle(0.283607 / 2).extrude(0.5625))

# Draw another circle centered at the same point with a diameter of 0.283044 units, which is half the diameter of the original circle, on the top face of the cylinder
result = result.faces("<Z").workplane().circle(0.283607 / 4).extrude(0.1875)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")