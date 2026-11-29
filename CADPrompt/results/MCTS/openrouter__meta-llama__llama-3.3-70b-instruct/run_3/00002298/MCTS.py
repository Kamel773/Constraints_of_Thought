from cadquery import cq

# Step 1: Sketch a rectangle with dimensions of length 0.75 units and width 0.28043 units as the base of the prism.
result = cq.Workplane("XY").rect(0.75, 0.28043)

# Step 2: Extrude the base sketch to a height of 0.02045 units to create the rectangular prism.
result = result.extrude(0.02045)

# Step 3: Create a smaller rectangular sketch with dimensions of length 0.318403 units and width 0.157741 units, positioned centered along the length and offset above the midpoint of the width by 0.021963 units, to define the cut-out area within the larger prism.
cutout = cq.Workplane("XY").rect(0.318403, 0.157741).translate((0.75/2 - 0.318403/2, 0.28043/2 + 0.021963 - 0.157741/2))

# Step 4: Cut out the smaller rectangular sketch from the larger prism and then rotate the resulting part by -90 degrees around the x-axis to achieve the desired orientation, followed by adjusting its position for proper alignment in 3D space.
result = result.cut(cutout.extrude(0.02045)).rotate(cq.Vector(1,0,0), -90)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")