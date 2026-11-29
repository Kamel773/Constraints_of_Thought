from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.333333 units and a width of 0.066667 units on the X-Y plane.
rect = cq.Workplane("XY").rect(0.333333, 0.066667)

# Step 2: Extrude the sketched rectangle to a height of 0.083333 units to create the base of the object.
base = rect.extrude(0.083333)

# Step 3: Create a cylinder with a radius of 0.022222 units and a height of 0.666667 units.
cyl = cq.Workplane("XY").circle(0.022222).extrude(0.666667)

# Step 4: Position the cylinder on one side of the extruded rectangle, close to the edge and protruding from the top surface.
# First, calculate the position of the cylinder. The cylinder should be centered along the height of the rectangle.
# The height of the cylinder is 0.666667 units, and the height of the rectangle is 0.083333 units.
# So, the cylinder should be positioned at a height of (0.666667 - 0.083333) / 2 = 0.291667 units above the top surface of the rectangle.
# The cylinder should be positioned close to the edge of the rectangle, which is at x = 0.333333 / 2 = 0.166667 units from the center.
# The radius of the cylinder is 0.022222 units, so it should be positioned at x = 0.166667 - 0.022222 = 0.144445 units from the center.
assembly = base.union(cyl.translate((0.144445, 0, 0.083333)))

# Save the output as an STL file.
assembly.val().exportStl("MCTS.stl")