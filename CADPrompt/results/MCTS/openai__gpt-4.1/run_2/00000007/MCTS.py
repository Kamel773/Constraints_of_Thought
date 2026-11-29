import cadquery as cq

# Step 1: Sketch a circle with a radius of 0.75 units on the XY plane
result = (
    cq.Workplane("XY")
    .circle(0.75)
    # Step 2: Extrude the circular sketch upward by 0.20923 units
    .extrude(0.20923)
)
# Step 3: Ensure the extruded solid is oriented so its base lies flat on the XY plane (default behavior)

# Export the result as an STL file
result.val().exportStl("MCTS.stl")