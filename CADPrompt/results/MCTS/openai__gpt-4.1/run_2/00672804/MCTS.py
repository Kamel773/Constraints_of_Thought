import cadquery as cq

# Step 1: Sketch a 1.5 by 1.5 unit square on the XY plane
result = (
    cq.Workplane("XY")
    .rect(1.5, 1.5)
    # Step 2: Extrude the square sketch upward to a height of 0.1125 units
    .extrude(0.1125)
    # Step 3: Sketch a circle with a diameter of 0.15 units at the center of the square's top face and cut the hole
    .faces('>Z').workplane()
    .hole(0.15)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")