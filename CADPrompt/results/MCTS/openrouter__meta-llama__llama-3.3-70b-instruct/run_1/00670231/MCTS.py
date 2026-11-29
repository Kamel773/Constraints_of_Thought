from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.9 units and a width of 1.5 units as the base shape.
rect = cq.Workplane("XY").rect(0.9, 1.5)

# Step 2: Extrude the sketched rectangle to a height of 0.75 units to create a 3D rectangular solid.
rectangular_solid = rect.extrude(0.75)

# Step 3: Cut a circular hole with a diameter of 0.45 units in the middle of the rectangular solid, offset by 0.075 units from the center towards the left.
circular_hole = rectangular_solid.faces("+Z").workplane().center(-0.075, 0).circle(0.225).cutThruAll()

# Export the final solid to an STL file
circular_hole.val().exportStl("MCTS.stl")