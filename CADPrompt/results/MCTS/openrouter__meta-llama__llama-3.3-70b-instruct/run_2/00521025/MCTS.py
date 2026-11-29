from cadquery import cq

# Step 1: Sketch a rectangle with dimensions of 1 unit in length and 0.1 unit in width as the base of the rectangular prism.
result = cq.Workplane("XY").rect(1, 0.1)

# Step 2: Extrude the sketched rectangle to a height of 1.25 units to form the rectangular prism.
result = result.extrude(1.25)

# Step 3: Cut a rectangular hole with dimensions of 0.5 units in length, 0.1 units in width, and 0.075 units in height, positioned centered horizontally and 0.25 units from the bottom of the prism.
hole = cq.Workplane("XY").rect(0.5, 0.1).extrude(0.075)
result = result.faces("<Z").fillet(0.01).cut(hole.translate((0.25,0,0.25)))

# Step 4: Translate the resulting rectangular prism with the hole to a desired position for better visualization and alignment in the CAD environment.
result = result.translate((0.5, 0, 0))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")