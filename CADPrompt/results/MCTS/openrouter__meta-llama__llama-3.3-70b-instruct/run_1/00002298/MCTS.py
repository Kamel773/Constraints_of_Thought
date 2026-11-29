from cadquery import cq

# Step 1: Sketch a rectangle with dimensions of length 0.75 units and width 0.28043 units as the base of the prism.
result = cq.Workplane('XY').rect(0.75, 0.28043)

# Step 2: Extrude the base sketch to a height of 0.02045 units to create the rectangular prism.
result = result.extrude(0.02045)

# Step 3: Create a smaller rectangular cut-out with dimensions of length 0.318403 units and width 0.157741 units, positioning it centered along the length and offset above the midpoint of the width by 0.021963 units within the larger prism.
result = result.faces('>Z').workplane().center(0, 0.021963).rect(0.318403, 0.157741).cutThruAll()

# Step 4: Rotate the entire part by -90 degrees around the x-axis and adjust its position to be centered and aligned properly in the 3D space.
result = result.rotate((1,0,0), (0,0,0), -90).translate((0, -0.140215, 0))

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")