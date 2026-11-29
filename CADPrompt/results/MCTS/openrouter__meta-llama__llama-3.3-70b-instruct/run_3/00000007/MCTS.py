from cadquery import cq

# Create a circular sketch with a radius of 0.75 units.
result = cq.Workplane("XY").circle(0.75).extrude(0.20923)

# Position the extruded shape in a standard orientation to prepare for further modifications or export.
result = result.faces("+Z").fillet(0.01)

# Export the result to an STL file
result.val().exportStl("MCTS.stl")