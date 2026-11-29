from cadquery import cq

# Step 1: Create a sketch of a long rectangle with specific dimensions.
rect_length = 0.051687
rect_width = 0.120604
rect = cq.Workplane("XY").rect(rect_length, rect_width)

# Step 2: Draw a sketch of an isosceles trapezium with a base length equal to the shorter edge of the rectangle.
trapezium_base = 0.051687
trapezium_top = 0.02  # Example value for trapezium_top, ensuring trapezium_top < trapezium_base
trapezium_height = 0.05  # Example value for trapezium_height
trapezium = (
    cq.Workplane("XY")
    .moveTo(0, trapezium_base / 2)
    .lineTo(trapezium_base / 2, trapezium_base / 2)
    .lineTo(trapezium_base / 2, -trapezium_base / 2)
    .lineTo(0, -trapezium_base / 2)
    .close()
    .moveTo(0, (trapezium_base - trapezium_top) / 2)
    .lineTo(trapezium_height, (trapezium_base - trapezium_top) / 2)
    .lineTo(trapezium_height, -(trapezium_base - trapezium_top) / 2)
    .lineTo(0, -(trapezium_base - trapezium_top) / 2)
    .close()
)

# Step 3: Attach the trapezium to the rectangle at the shorter edge.
rect = rect.extrude(0.01) # extrude the rectangle to create a solid
trapezium = trapezium.extrude(0.01) # extrude the trapezium to create a solid
combined = rect.union(trapezium)

# Step 4: Extrude the combined shape to a specified height to form the 3D object.
height = 0.75
result = combined.faces('>Z').extrude(height)

# Export the result as an STL file
result.val().exportStl("Const.stl")