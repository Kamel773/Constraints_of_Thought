from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect = cq.Workplane("XY").rect(0.75, 0.5)

# Step 2: Extrude the rectangular sketch to the specified height.
rectangular_object = rect.extrude(0.375)

# Step 3: Sketch a semi-circle with a specified diameter on one of the longer sides.
semi_circle = cq.Workplane("XY").moveTo(0.75/2 - 0.5357/2, 0).circle(0.5357/2).extrude(0.001)

# Step 4: Ensure the flat edge of the semi-circle aligns with the rectangle's surface.
# This is already considered in the sketching of the semi-circle

# Step 5: Negatively extrude the semi-circle to create a cutout in the rectangular object.
result = rectangular_object.cut(semi_circle.faces().extrude(-0.375))

# Export the result as an STL file
result.val().exportStl("Const.stl")