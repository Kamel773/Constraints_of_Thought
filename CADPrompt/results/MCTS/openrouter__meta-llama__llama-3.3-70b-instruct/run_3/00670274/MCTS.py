from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.333015 units and a width of 0.908225 units to serve as the base of the object.
rect = cq.Workplane("XY").rect(0.333015, 0.908225)

# Step 2: Extrude the sketched rectangle to a height of 0.006055 units to create the main rectangular volume.
main_rect = rect.extrude(0.006055)

# Step 3: Create four small square cutouts at each corner of the rectangle, each with dimensions of 0.090822 units by 0.090822 units and a depth equal to the height of the rectangle, to subtract from the main rectangular volume.
cutout1 = cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055).translate((0, 0, 0))
cutout2 = cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055).translate((0.242193, 0, 0))
cutout3 = cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055).translate((0, 0.817403, 0))
cutout4 = cq.Workplane("XY").rect(0.090822, 0.090822).extrude(0.006055).translate((0.242193, 0.817403, 0))

# Step 4: Subtract the four small square cutouts from the main rectangular volume to create the final object with cutouts at each corner.
result = main_rect.cut(cutout1).cut(cutout2).cut(cutout3).cut(cutout4)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")