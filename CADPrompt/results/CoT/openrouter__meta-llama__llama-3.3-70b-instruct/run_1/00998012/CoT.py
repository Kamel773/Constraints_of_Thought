from cadquery import cq

# Create a rectangle with the specified dimensions
rect = cq.Workplane("XY").rect(0.9375, 1.5)

# Extrude the rectangle to form the base block
base_block = rect.extrude(0.375)

# Create an "L"-shaped sketch
L_sketch = (cq.Workplane("XY")
             .moveTo(0, 0)
             .lineTo(0.234375, 0)
             .lineTo(0.234375, 0.328125)
             .lineTo(0.9375, 0.328125)
             .close())

# Position the "L"-shaped sketch on top of the rectangle
L_sketch = L_sketch.translate((0, 0, 0.375))

# Extrude the "L"-shaped sketch upwards to create an L-shaped block
L_block = L_sketch.extrude(0.375)

# Combine the base block and the L-shaped block
result = base_block.union(L_block)

# Center the entire structure by translating it vertically by half the height of the base block
result = result.translate((0, 0, -0.1875))

# Export the result as an STL file
result.val().exportStl("CoT.stl")