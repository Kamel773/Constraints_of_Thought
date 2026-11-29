import cadquery as cq

# Sketch a rectangle (width 0.75, length 0.42) on the XY plane
result = (
    cq.Workplane("XY")
    .rect(0.75, 0.42)
    .extrude(0.015)
)

# Ensure the extruded solid is oriented with its base on the XY plane (default for this workflow)

# Export the final solid as an STL file
result.val().exportStl("MCTS.stl")