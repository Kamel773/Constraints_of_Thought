from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units by 0.52105 units to serve as the base of the rectangular prism.
rect = cq.Workplane("XY").rect(1.5, 0.52105)

# Step 2: Extrude the sketched rectangle to a height of 0.15789 units to form the rectangular prism.
prism = rect.extrude(0.15789)

# Step 3: Cut out a semi-circle shape with a diameter of 1.701232 units from the center of one of the longer faces of the rectangular prism, extruding it through the height of the prism.
semicircle = cq.Workplane("XY").moveTo(0.75, 0).circle(0.850616).extrude(0.15789)

# Step 4: Position the semi-circle cutout to align with the center of one of the longer faces of the rectangular prism, ensuring it is extruded through the entire height of the prism.
cutout = semicircle
result = prism.cut(cutout)
result.val().exportStl("MCTS.stl")