from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.333333 units and a width of 0.066667 units on the X-Y plane.
rect = cq.Workplane("XY").rect(0.333333, 0.066667)

# Step 2: Extrude the sketched rectangle to a height of 0.083333 units to create the base of the object.
base = rect.extrude(0.083333)

# Step 3: Create a cylinder with a radius of 0.022222 units and a height of 0.666667 units.
cyl = cq.Workplane("XY").circle(0.022222).extrude(0.666667)

# Step 4: Position the cylinder on one side of the extruded rectangle, close to the edge and protruding from the top surface.
# To align the cylinder with the edge of the rectangle, we need to calculate the position.
# Let's assume we want to place it at the center of the length, close to one of the edges along the width.
# The width is 0.066667 units, so the distance from the center to the edge along the width is half of that.
cyl_pos = (0.333333 / 2, -0.066667 / 2 + 0.022222, 0.083333)
# Now, let's position the cylinder.
result = base.union(cyl.translate(cyl_pos))

# Save the result as an STL file.
result.val().exportStl("MCTS.stl")