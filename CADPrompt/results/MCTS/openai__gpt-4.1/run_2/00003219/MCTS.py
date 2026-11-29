import cadquery as cq

# Step 1: Create a circle with a radius of 0.27226 units on the XY plane
result = (
    cq.Workplane("XY")
    .circle(0.27226)
    # Step 2: Extrude the sketched circle upward by 1.23718 units to form the cylinder
    .extrude(1.23718)
)

# (Step 3: Verification would be done separately, so only modeling code is required)

# Export the result as STL
result.val().exportStl("MCTS.stl")