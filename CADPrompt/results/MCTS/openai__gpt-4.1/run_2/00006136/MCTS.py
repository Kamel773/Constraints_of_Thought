import cadquery as cq

# Define base and height
base = 1.04094
height = 0.465517
extrude_depth = 0.75

# Sketch the right triangle on the XY plane with right angle at (0,0)
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (base, 0), (0, height), (0, 0)])
    .close()
    .extrude(extrude_depth)
)

# Export as STL
triangle.val().exportStl("MCTS.stl")