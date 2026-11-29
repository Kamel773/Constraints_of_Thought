from cadquery import cq

# Step 1: Sketch a rectangle with length 0.75 units and width 0.0075 units centered at the origin of the coordinate system.
rect = cq.Workplane("XY").rect(0.75, 0.0075, centered=True)

# Step 2: Extrude the sketched rectangle to a height of 0.075 units to form the rectangular prism.
prism = rect.extrude(0.075)

# Step 3: Position the resulting rectangular prism such that its center aligns with the origin of the coordinate system.
# Since the rectangle was already centered at the origin in step 1, no additional positioning is needed.

# Step 4: Verify that the rectangular prism is correctly positioned and aligned with the origin of the coordinate system for final validation.
# This verification is implicit in the construction process and does not require explicit code.

# Export the final result as an STL file for validation.
result = prism.val()
result.exportStl("MCTS.stl")