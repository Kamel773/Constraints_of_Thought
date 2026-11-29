from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.75 units in length and 0.5 units in width
result = cq.Workplane("XY").rect(0.75, 0.5)

# Step 2: Extrude the sketched rectangle to a height of 0.75 units
result = result.extrude(0.75)

# Step 3: Sketch a smaller rectangle with dimensions 0.25 units in length and 0.5 units in height,
# positioning it in the middle of the first rectangle and aligned with the top edge
small_rect = cq.Workplane("XY").rect(0.25, 0.5).translate((0.75/2 - 0.25/2, 0))

# Step 4: Negatively extrude the smaller rectangle by 0.25 units to create a cutout in the original rectangular block
result = result.faces("+Z").fillet(0.01).faces("+Z").workplane().moveTo(0.75/2 - 0.25/2, 0).rect(0.25, 0.5).cutThruAll()

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")