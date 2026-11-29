from cadquery import cq

# Step 1: Sketch a rectangle on the XY plane with length 1.5 units and width 0.83721 units, centered at the origin.
rect = cq.Workplane("XY").rect(1.5, 0.83721, centered=True)

# Step 2: Extrude the sketched rectangle to a height of 0.07849 units to create the rectangular prism.
prism = rect.extrude(0.07849)

# Step 3: The positioning is inherently handled by specifying the rectangle as centered in step 1.
#         Thus, no additional steps are needed for positioning.
result = prism.val()
result.exportStl("MCTS.stl")