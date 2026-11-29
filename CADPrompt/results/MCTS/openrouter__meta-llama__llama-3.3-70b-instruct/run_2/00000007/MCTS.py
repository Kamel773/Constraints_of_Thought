from cadquery import cq

# Create a circular sketch with a radius of 0.75 units.
result = cq.Workplane("XY").circle(0.75).extrude(0.20923)

# Position the extruded cylinder in a standard orientation
result = result.translate((0, 0, 0))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")