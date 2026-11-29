from cadquery import cq

# Step 1: Sketch a rectangle with dimensions of 1 unit in length and 0.1 unit in width to serve as the base of the rectangular prism.
result = cq.Workplane("XY").rect(1, 0.1)

# Step 2: Extrude the sketched rectangle to a height of 1.25 units to form the rectangular prism.
result = result.extrude(1.25)

# Step 3: Create a rectangular hole with dimensions of 0.5 units in length, 0.1 units in width, and 0.075 units in height, positioned centered horizontally and 0.25 units from the bottom of the prism.
hole = cq.Workplane("XY").rect(0.5, 0.1).extrude(0.075)
result = result.faces("<Z").fillet(0.01).faces(">Z").fillet(0.01)
result = result.faces("XY").workplane(-1.25 + 0.25 + 0.075/2).rect(0.5, 0.1).cutThruAll()

# Step 4: Translate the entire rectangular prism structure slightly along the x and y axes for better positioning and visualization.
result = result.translate((0.5, 0.5, 0))

# Save the result as an STL file
result.val().exportStl("MCTS.stl")