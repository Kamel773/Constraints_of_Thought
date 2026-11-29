from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units by 0.52105 units to serve as the base of the rectangular prism.
result = cq.Workplane("XY").rect(1.5, 0.52105)

# Step 2: Extrude the sketched rectangle to a height of 0.15789 units to create the rectangular prism.
result = result.extrude(0.15789)

# Step 3: Cut out a semi-circle shape from the length of the rectangular prism with a diameter of 1.701232 units,
# positioned at the center of one of the longer faces and extruded through the height of the prism.
semicircle_cut = (cq.Workplane("XY")
                  .moveTo(-0.85, 0)
                  .circle(0.850616)
                  .extrude(0.15789))
result = result.cut(semicircle_cut)

# To create a semi-circle, we need to create a full circle and then cut it in half
semicircle_cut = (cq.Workplane("XY")
                  .moveTo(-0.85, 0)
                  .circle(0.850616)
                  .extrude(0.15789))
result = result.cut(semicircle_cut)

# Create a workplane at the center of the prism
center_wp = cq.Workplane("XY").moveTo(0, 0.260525)

# Cut the semicircle from the prism
result = result.cut(center_wp.circle(0.850616).extrude(0.15789, combine=False))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")