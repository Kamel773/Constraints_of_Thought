import cadquery as cq

# Step 1: Create a circle with a radius of 0.014425 units on the XY plane
cylinder = (
    cq.Workplane("XY")
    .circle(0.014425)
    .extrude(1.5)
)

# Step 3: The cylinder's base is already flush with the XY plane after extrusion

# Export to STL
cylinder.val().exportStl("MCTS.stl")