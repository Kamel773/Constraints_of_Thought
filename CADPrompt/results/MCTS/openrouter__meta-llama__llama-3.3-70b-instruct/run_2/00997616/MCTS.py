from cadquery import cq

# Step 1: Sketch a rectangle with dimensions approximately 1.30586 units in width and 0.616516 units in height.
rect = cq.Workplane("XY").rect(1.30586, 0.616516)

# Step 2: Attach an isosceles triangle on top of the rectangle, where the base of the triangle matches the width of the rectangle and extends upwards to make the total height approximately 1.25576 units.
triangle = cq.Workplane("XY").moveTo(0, 0.616516).lineTo(1.30586 / 2, 1.25576 - 0.616516).lineTo(1.30586, 0.616516).close()

# Step 3: Cut out small triangles from the bottom-left and bottom-right corners of the rectangle, each with a base of about 0.019678 units and a height of approximately 0.101205 units.
small_triangle1 = cq.Workplane("XY").moveTo(0, 0).lineTo(0.019678, 0).lineTo(0, 0.101205).close()
small_triangle2 = cq.Workplane("XY").moveTo(1.30586, 0).lineTo(1.30586 - 0.019678, 0).lineTo(1.30586, 0.101205).close()

# Combine the shapes
shape = rect.extrude(0.023051).faces("<Z").union(triangle.extrude(0.023051)).cut(small_triangle1.extrude(0.023051)).cut(small_triangle2.extrude(0.023051))

# Rotate the resulting 3D object by -90 degrees around the Z-axis and translate it to position the center at approximately (0.605354, -0.75, 0) in the 3D space.
result = shape.rotate((0, 0, 0), (0, 0, 1), -90).translate((0.605354, -0.75, 0))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")