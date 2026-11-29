from cadquery import cq

cq = cq

# Step 1: Sketch a circle with a diameter of 0.95 units as the base of the cylindrical object.
result = cq.Workplane('XY').circle(0.475).extrude(0.475)

# Step 2: The circle is already extruded in step 1, so we can move on to step 3.

# Step 3: Sketch a thin rectangle centered on the top surface of the cylinder with a width of 0.76 units and a length of 0.7 units.
rectangle = cq.Workplane('XY').rect(0.38, 0.35).extrude(0.0275)

# Step 4: Extrude the thin rectangle vertically to a height of 0.2375 units to complete the 3D model.
result = result.union(rectangle.translate((0, 0, 0.475 - 0.0275)))
result = result.union(result.faces('>Z').workplane().rect(0.38, 0.35).extrude(0.2375))

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")