from cadquery import cq

# Create a rectangular block
result = (cq.Workplane("XY").rect(0.5, 0.5).extrude(0.633333))

# Add a cylinder on top of the block
result = (result.faces(">Z").workplane().circle(0.158333).extrude(0.116667))

# Hollow out a portion from the bottom of the rectangle
result = (result.faces("<Z").workplane().rect(0.411666, 0.411666).extrude(-0.483333))

# Translate the entire model so that the base of the rectangle aligns with the ground plane
result = (result.translate((0, 0, -0.05)))

# Export the model as an STL file
result.val().exportStl("ToT.stl")