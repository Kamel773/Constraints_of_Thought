from cadquery import cq

# Create a rectangular block
block = cq.Workplane("XY").rect(0.5, 0.5).extrude(0.633333)

# Hollow out a portion from the bottom of the rectangle
cavity = cq.Workplane("XY").rect(0.411666, 0.411666).extrude(0.533333)
block = block.faces("<Z").fillet(0.01).cut(cavity.translate((0, 0, 0.05)))

# Add a cylinder on top of the block
cylinder = cq.Workplane("XY").circle(0.158333).extrude(0.116667)
block = block.faces(">Z").fillet(0.01).union(cylinder)

# Translate the entire model so that the base of the rectangle aligns with the ground plane
model = block.translate((0, 0, -0.633333 + 0.05 + 0.533333))

# Export the model as an STL file
model.val().exportStl("CoT.stl")