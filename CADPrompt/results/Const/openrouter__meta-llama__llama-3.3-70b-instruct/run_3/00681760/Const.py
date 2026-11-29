from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125
rect = cq.Workplane('XY').rect(rect_length, rect_width).extrude(rect_height)

# Step 2: Define an isosceles trapezium sketch with given base lengths and height.
trapezium_longer_base = 0.525
trapezium_shorter_base = 0.3
trapezium_height = 0.1125
trapezium = (cq.Workplane('XY')
                .moveTo(0, trapezium_shorter_base/2)
                .lineTo(trapezium_longer_base/2 - trapezium_shorter_base/2, trapezium_height)
                .lineTo(trapezium_longer_base/2 + trapezium_shorter_base/2, trapezium_height)
                .lineTo(0, trapezium_shorter_base/2)
                .close())

# Step 3: Extrude the trapezium sketch to create a solid.
trapezium_extruded = trapezium.extrude(trapezium_height)

# Step 4: Attach the smaller base of the trapezium to one of the longer edges of the rectangle.
combined = rect.union(trapezium_extruded.translate((0, rect_width/2 - trapezium_shorter_base/2, 0)))

# Step 5: The combined sketch of the rectangle and trapezium is already extruded, so no need to extrude again.
final = combined

# Save the output as STL file
final.val().exportStl("Const.stl")