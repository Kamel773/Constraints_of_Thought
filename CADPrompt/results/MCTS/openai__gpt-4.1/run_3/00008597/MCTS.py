import cadquery as cq

# Sketch a square with sides of 1.5 units on the XY plane
result = (
    cq.Workplane('XY')
    .rect(1.5, 1.5)
    .extrude(0.75)
)

# Ensure the extruded solid is positioned with its base on the XY plane (default behavior)
# Export the result as an STL file
result.val().exportStl("MCTS.stl")