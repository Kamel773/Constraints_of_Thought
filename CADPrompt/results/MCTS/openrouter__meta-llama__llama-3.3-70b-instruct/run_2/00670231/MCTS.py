from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.9 units and a width of 1.5 units.
rect = cq.Workplane("XY").rect(0.9, 1.5)

# Step 2: Extrude the sketched rectangle to a height of 0.75 units.
extruded_rect = rect.extrude(0.75)

# Step 3: Cut a circular hole with a diameter of 0.45 units in the middle of the extruded rectangle, offset by 0.075 units from the center towards the left.
circular_hole = cq.Workplane("XY").moveTo(-0.075, 0).circle(0.225).extrude(0.75)
result = extruded_rect.cut(circular_hole)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")