from cadquery import cq

# Step 1: Sketch a rectangle with dimensions of length 0.75 units and width 0.28043 units as the base of the rectangular prism.
result = cq.Workplane("XY").rect(0.75, 0.28043)

# Step 2: Extrude the base sketch to a height of 0.02045 units to create the rectangular prism.
result = result.extrude(0.02045)

# Step 3: Create a smaller rectangular sketch with dimensions of length 0.318403 units and width 0.157741 units, then position it centered along the length and offset above the midpoint of the width of the larger rectangle by 0.021963 units to define the cut-out area.
cutout = cq.Workplane("XY").rect(0.318403, 0.157741).translate([(0.75 - 0.318403) / 2, (0.28043 - 0.157741) / 2 + 0.021963, 0])

# Step 4: Cut out the smaller rectangle from the larger prism and then rotate the resulting part by -90 degrees around the x-axis to achieve the desired orientation, followed by adjustments to center and align it properly in the 3D space.
result = result.cut(cutout.extrude(0.02045)).rotate((0, 0, 0), (1, 0, 0), -90)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")