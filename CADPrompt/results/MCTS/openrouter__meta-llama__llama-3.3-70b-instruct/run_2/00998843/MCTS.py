from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.5 units in length and 0.75 units in width as the base of the tiered object.
base = cq.Workplane("XY").rect(0.5, 0.75).extrude(0.15)

# Step 2: Sketch another rectangle on top of the first, with dimensions 0.5 units in length and 0.35 units in width, positioned at one end of the base rectangle to create the upper section of the tiered object.
upper = cq.Workplane("XY").rect(0.5, 0.35).extrude(0.15)

# Position the upper section on top of the base section
compound = base.union(upper.translate((0, 0.2, 0.15)))

# Create a circular hole with a diameter of 0.2 units through the center of the upper rectangular block
hole = cq.Workplane("XY").circle(0.1).extrude(0.3)

# Position the hole at the center of the upper block
hole_translate = hole.translate((0, 0, 0.15))

# Subtract the hole from the compound
result = compound.cut(hole_translate)

# Adjust the position of the entire model so that its geometric center aligns with the origin of the coordinate system
final_result = result.translate((0, -0.2, -0.075))

# Save the output as an STL file
final_result.val().exportStl("MCTS.stl")