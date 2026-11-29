from cadquery import cq

# Create a rectangle with specific dimensions
rect = cq.Workplane("XY").rect(0.9375, 1.5).extrude(0.375)

# Design an "L"-shaped sketch
L_sketch = (cq.Workplane("XY")
              .moveTo(0, 0)
              .lineTo(0.234375, 0)
              .lineTo(0.234375, 0.328125)
              .lineTo(0.9375, 0.328125)
              .close()
              .extrude(0.375))

# Position the "L"-shaped sketch on top of the rectangle
L_block = rect.faces(">Z").fillet(0.01).workplane().moveTo(0, 0).union(L_sketch)

# Translate the entire structure vertically by half the height of the base block
result = L_block.translate((0, 0, -0.1875))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")