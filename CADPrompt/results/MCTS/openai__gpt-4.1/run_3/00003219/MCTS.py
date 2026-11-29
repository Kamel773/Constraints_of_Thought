import cadquery as cq

# Step 1: Sketch a circle with a radius of 0.27226 units on the XY plane, centered at the origin
cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(0.27226)
    # Step 2: Extrude the sketched circle to a height of 1.23718 units
    .extrude(1.23718, both=False)
)

# Step 3: The cylinder is already centered on the origin due to sketch placement

# Export the result as STL
cylinder.val().exportStl("MCTS.stl")