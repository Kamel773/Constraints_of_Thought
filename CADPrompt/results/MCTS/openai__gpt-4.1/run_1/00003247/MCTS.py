import cadquery as cq

# Step 1: Create a rectangle with a width of 0.7 units (Y direction) and a height of 0.3 units (X direction) on the XY plane
# Step 2: Extrude the rectangle by 0.3 units along the Z axis to form a prism
prism = (
    cq.Workplane("XY")
    .rect(0.7, 0.3)  # width along Y, height along X
    .extrude(0.3)
)
# Step 3: Position the prism so that its longest side aligns with the Y axis (already done by using 0.7 as width in Y)
# (No further rotation needed)

# Export the result
prism.val().exportStl("MCTS.stl")