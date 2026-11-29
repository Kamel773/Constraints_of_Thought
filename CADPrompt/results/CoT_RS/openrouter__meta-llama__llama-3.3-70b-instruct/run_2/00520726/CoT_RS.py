from cadquery import cq

# Create a rectangular block
block = cq.Workplane("XY").rect(0.5, 0.5).extrude(0.633333)

# Create a cylinder
cylinder = cq.Workplane("XY").circle(0.158333).extrude(0.116667)

# Hollow out a portion from the bottom of the rectangle
cavity = cq.Workplane("XY").rect(0.411666, 0.411666).extrude(-0.533333 + 0.05)

# Assemble the model
model = block.faces("top").fillet(0.01)
model = model.faces("top").workplane().union(cylinder)
model = model.faces("bottom").fillet(0.01)
model = model.faces("bottom").workplane(-0.05).union(cavity)
model = model.cut(cavity)

# Translate the entire model
model = model.translate((0, 0, -0.633333 + 0.05 + 0.533333))

# Save the model
model.val().exportStl("CoT_RS.stl")