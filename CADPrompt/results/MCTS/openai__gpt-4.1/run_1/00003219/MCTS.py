import cadquery as cq

# Step 1: Sketch a circle with a radius of 0.27226 units on the XY plane, centered at the origin
cylinder = (
    cq.Workplane("XY")
    .center(0, 0)  # Step 3: Ensure the cylinder is centered on the origin for proper alignment
    .circle(0.27226)
    .extrude(1.23718)  # Step 2: Extrude to the required height
)

# Export the result as an STL file
cylinder.val().exportStl("MCTS.stl")