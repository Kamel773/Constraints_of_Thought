from cadquery import cq

# Create a rectangle with specific dimensions
rect = cq.Workplane("XY").rect(0.9375, 1.5)

# Extrude the rectangle to form the base block
base_block = rect.extrude(0.375)

# Design an "L"-shaped sketch
L_sketch = (cq.Workplane("XY")
                .moveTo(0, 0)
                .lineTo(0.234375, 0)
                .lineTo(0.234375, 0.328125)
                .lineTo(0.9375, 0.328125)
                .close())

# Position the "L"-shaped sketch on top of the rectangle
L_block = L_sketch.extrude(0.375)

# Combine the base block and the L-shaped block
result = base_block.union(L_block.translate((0, 1.5 - 0.328125, 0.375)))

# Center the structure vertically
final_result = result.translate((0, 0, -0.1875))

# Save the result as an STL file
final_result.val().exportStl("CoT.stl")