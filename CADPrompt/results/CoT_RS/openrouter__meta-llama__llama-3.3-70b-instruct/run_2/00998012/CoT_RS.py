from cadquery import cq

# Create a rectangle with specific dimensions
rect = cq.Workplane("XY").rect(0.9375, 1.5).extrude(0.375)

# Design an "L"-shaped sketch
L_shape = (cq.Workplane("XY")
               .moveTo(0, 0)
               .lineTo(0.234375, 0)
               .lineTo(0.234375, 0.328125)
               .lineTo(0.9375, 0.328125)
               .close()
               .extrude(0.375)
              )

# Position the "L"-shaped sketch on top of the rectangle
result = rect.union(L_shape.translate((0, 0, 0.375)))

# Center the structure vertically by translating it
final_result = result.translate((0, 0, -0.1875))

# Save the result as an STL file
final_result.val().exportStl("CoT_RS.stl")