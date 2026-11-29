import cadquery as cq

# Step 1: Sketch a square with 1.5 units length and width on the XY plane.
result = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    # Step 2: Extrude the square sketch to a height of 0.0255 units.
    .extrude(0.0255)
)

# Step 3: Sketch a rectangle with dimensions 0.12 units by 0.24 units centered on the top face of the extruded square, and cut it (empty rectangle)
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(0.12, 0.24)
    .cutBlind(-0.0255)
)

# Export as STL
result.val().exportStl("MCTS.stl")