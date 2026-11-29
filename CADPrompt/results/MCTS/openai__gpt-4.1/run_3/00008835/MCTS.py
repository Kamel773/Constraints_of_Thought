import cadquery as cq

# Sketch a square with sides of 0.02812 units on the XY plane
square = (
    cq.Workplane("XY")
    .rect(0.02812, 0.02812)
    .extrude(0.75)
)

# Ensure the extruded solid is oriented with its base on the XY plane (default behavior)

# Export to STL
square.val().exportStl("MCTS.stl")