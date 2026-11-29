from cadquery import cq

# Step 1: Create a rectangular base plate
base_plate = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.75)

# Step 2: Sketch a smaller rectangle for the cutout
smaller_rect = cq.Workplane("XY").rect(0.25, 0.5).extrude(0.25)

# Step 3: Position the smaller rectangle in the middle of the base plate, aligned with the top edge
smaller_rect = smaller_rect.translate((0.75/2 - 0.25/2, 0, 0.75 - 0.25))

# Step 4: Negatively extrude the smaller rectangle to create a cutout in the base plate
cutout = smaller_rect.translate((0, 0, -0.25))
result = base_plate.cut(cutout)
result.val().exportStl("Const.stl")