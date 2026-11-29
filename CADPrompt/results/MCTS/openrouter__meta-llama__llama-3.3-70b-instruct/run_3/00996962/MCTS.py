from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.5 units and a width of approximately 1.37143 units on the X-Y plane as the base of the rectangular plate.
rect_plate = cq.Workplane("XY").rect(1.5, 1.37143)

# Step 2: Extrude the sketched rectangle to a height of 0.078171 units to form the rectangular plate.
rect_plate = rect_plate.extrude(0.078171)

# Step 3: Sketch a smaller rectangle with a length of 0.085714 units and a height of 0.078171 units on the front profile of the plate, positioned at 0.685714 units from the left edge and centered vertically.
groove = cq.Workplane("XY").rect(0.085714, 0.078171).translate((0.685714, 0))

# Subtractively extrude the smaller rectangle through the centerline of the larger rectangle to create a slotted groove.
result = rect_plate - groove.extrude(0.078171)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")