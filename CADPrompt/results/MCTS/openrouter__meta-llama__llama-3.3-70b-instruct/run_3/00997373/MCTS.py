from cadquery import cq

# Step 1: Create a rectangular base sketch with dimensions 1.5 units in length and 0.016304 units in width.
rectangular_base = cq.Workplane("XY").rect(1.5, 0.016304)

# Step 2: Extrude the rectangular base sketch to a height of 1.22283 units to create the 3D rectangular object.
rectangular_object = rectangular_base.extrude(1.22283)

# Step 3: Create three cylindrical holes along the height of the rectangle, spaced 0.195652 units apart, with the first hole 0.433378 units from the left edge, and centered through the width of the rectangle.
hole1 = cq.Workplane("XY").circle(0.130435/2).extrude(1.22283)
hole2 = cq.Workplane("XY").circle(0.130435/2).extrude(1.22283).translate((0.195652, 0, 0))
hole3 = cq.Workplane("XY").circle(0.130435/2).extrude(1.22283).translate((0.391304, 0, 0))

# Step 4: Cut the cylindrical holes through the 3D rectangular object using the previously defined hole positions and dimensions.
result = rectangular_object.cut(hole1.translate((0.433378 - 0.078152, -0.008152, 0)))
result = result.cut(hole2.translate((0.433378 - 0.078152 + 0.195652, -0.008152, 0)))
result = result.cut(hole3.translate((0.433378 - 0.078152 + 0.391304, -0.008152, 0)))

# Save the output as an STL file
result.val().exportStl("MCTS.stl")