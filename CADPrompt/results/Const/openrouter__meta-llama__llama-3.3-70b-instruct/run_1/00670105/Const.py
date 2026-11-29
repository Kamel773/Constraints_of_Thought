from cadquery import cq

# Step 1: Create a rectangular base with specified dimensions
rectangular_base = cq.Workplane("XY").rect(0.477273, 0.2727275).extrude(0.01)

# Step 2: Create a triangular top with specified base length
triangle = cq.Workplane("XY").moveTo(0.2386365, 0.1363636).lineTo(0.477273, 0).lineTo(0, 0).close().extrude(0.01)

# Step 3: Combine the rectangular and triangular parts to form a pentagonal shape
pentagonal_shape = rectangular_base.union(triangle)

# Step 4: Extrude the pentagonal shape to create a prism with specified width
result = pentagonal_shape.faces("<Z").extrude(0.75)

# Save the result as an STL file
result.val().exportStl("Const.stl")