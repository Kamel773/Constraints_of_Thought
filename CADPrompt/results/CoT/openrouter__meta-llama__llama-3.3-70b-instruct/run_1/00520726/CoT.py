from cadquery import cq

# Create a rectangular block
block = cq.Workplane("XY").rect(0.5, 0.5).extrude(0.633333)

# Create a cylinder
_cylinder = cq.Workplane("XY").circle(0.158333).extrude(0.116667)

# Hollow out a portion from the bottom of the rectangle
cavity = cq.Workplane("XY").rect(0.411666, 0.411666).extrude(0.533333)

# Assemble the model
model = (block - cavity.translate((0, 0, 0.05))) + _cylinder.translate((0, 0, 0.633333))

# Translate the entire model so that the base of the rectangle aligns with the ground plane
model = model.translate((0, 0, -0.633333 + 0.05 + 0.533333))

# Save the output as an STL file
model.val().exportStl("CoT.stl")