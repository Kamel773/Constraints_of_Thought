from cadquery import cq

# Step 1: Create a sketch of a long rectangle with specific dimensions.
rect = cq.Workplane("XY").rect(0.120604, 0.051687).extrude(0.75)

# Step 2: Draw a sketch of an isosceles trapezium with a base length equal to the shorter edge of the rectangle.
trapezium = (cq.Workplane("XY").moveTo(0, 0).line(0.051687, 0).line(0, 0.01).line(-0.051687 + 0.01, 0).close()).extrude(0.75)

# Step 3: Attach the base of the trapezium to the shorter edge of the rectangle.
combined = rect.union(trapezium)

# Save the result as an STL file
combined.val().exportStl("Const.stl")