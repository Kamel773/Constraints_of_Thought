from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.05964 units by 0.56859 units to serve as the base of the original rectangular prism.
result = cq.Workplane("XY").rect(1.05964, 0.56859)

# Step 2: Extrude the sketched rectangle to a height of 0.26362 units to create the original rectangular prism.
result = result.extrude(0.26362)

# Step 3: Sketch a rectangle with dimensions 0.206758 units by 0.56859 units, positioned at the right side of the original prism, to define the base of the cut-out section.
cutout = cq.Workplane("XY").rect(0.206758, 0.56859).translate((1.05964 - 0.206758, 0))

# Step 4: Extrude the sketched cut-out rectangle to a height of 0.186082 units and subtract it from the original prism to create the cut-out section.
cutout = cutout.extrude(0.186082)
result = result.cut(cutout)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")