from cadquery import cq

# Step 1: Sketch a rectangle with dimensions approximately 1.30586 units in width and 0.616516 units in height.
rect = cq.Workplane("XY").rect(1.30586, 0.616516)

# Step 2: Attach an isosceles triangle on top of the rectangle, where the base of the triangle matches the width of the rectangle and extends upwards to make the total height approximately 1.25576 units.
triangle = cq.Workplane("XY").moveTo(0, 0.616516).lineTo(1.30586 / 2, 1.25576 - 0.616516).lineTo(1.30586, 0.616516).close()

# Step 3: Cut out small triangles from the bottom-left and bottom-right corners of the rectangle, each with a base of about 0.019678 units and a height of approximately 0.101205 units.
small_triangle1 = cq.Workplane("XY").moveTo(0, 0).lineTo(0.019678, 0).lineTo(0, 0.101205).close()
small_triangle2 = cq.Workplane("XY").moveTo(1.30586 - 0.019678, 0).lineTo(1.30586, 0).lineTo(1.30586, 0.101205).close()

# Combine all the operations into a single workflow
result = (cq.Workplane("XY")
          .add(rect)
          .add(triangle)
          .cut(small_triangle1)
          .cut(small_triangle2)
          .extrude(0.023051)
          )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")