from cadquery import cq

# Create a rectangular block
block = cq.Workplane("XY").rect(0.5, 0.5).extrude(0.633333)

# Create a cylinder
cylinder = cq.Workplane("XY").circle(0.158333).extrude(0.116667)

# Hollow out a portion from the bottom of the rectangle
cavity = cq.Workplane("XY").rect(0.411666, 0.411666).extrude(0.533333)

# Assemble the model
model = block.faces(">Z").fillet(0.01).faces("<Z").fillet(0.01)
model = model.union(cylinder.translate((0, 0, 0.633333)))
model = model.cut(cavity.translate((0.044167, 0.044167, -0.05)))

# Translate the entire model
model = model.translate((0, 0, -0.633333 + 0.05 + 0.533333))

# Export the model as STL
model.val().exportStl("ToT.stl")