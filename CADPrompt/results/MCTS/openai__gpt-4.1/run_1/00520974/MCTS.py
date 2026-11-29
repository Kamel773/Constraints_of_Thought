import cadquery as cq

# Step 1: Sketch a square with sides of 0.25 units on the XY plane
result = (
    cq.Workplane("XY")
    .rect(0.25, 0.25)
    # Step 2: Extrude the square sketch to a height of 0.5 units
    .extrude(0.5)
)
# Step 3: Ensure the extruded solid is oriented with its base on the XY plane (default in CadQuery)

# Export the result to STL
result.val().exportStl("MCTS.stl")