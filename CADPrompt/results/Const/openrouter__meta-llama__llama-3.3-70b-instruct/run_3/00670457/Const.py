from cadquery import cq

# Step 1: Create a sketch of a long rectangle with specified dimensions.
rect_length = 0.051687
rect_width = 0.120604
rectangle = cq.Workplane("XY").rect(rect_length, rect_width)

# Step 2: Draw a sketch of an isosceles trapezium with a base equal to the shorter edge of the rectangle.
trapezium_base = 0.051687
trapezium_top = 0.1  # example value, can be adjusted
trapezium_height = 0.1  # example value, can be adjusted
trapezium = (cq.Workplane("XY")
               .moveTo(0, trapezium_base/2)
               .lineTo(trapezium_base/2, trapezium_base/2)
               .lineTo(trapezium_base/2 + trapezium_top/2, -trapezium_base/2)
               .lineTo(-trapezium_base/2 - trapezium_top/2, -trapezium_base/2)
               .close())

# Step 3: Attach the base of the trapezium to the shorter edge of the rectangle and extrude to create solids.
rectangle = rectangle.extrude(1)  # extrude rectangle to create a solid
trapezium = trapezium.extrude(1)  # extrude trapezium to create a solid
combined_shape = rectangle.union(trapezium)

# Step 4: Extrude is not needed here as we already extruded the shapes in step 3.
result = combined_shape

# Save the result as an STL file
result.val().exportStl("Const.stl")