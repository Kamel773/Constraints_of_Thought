import cadquery as cq
# Step 1: Sketch a circle with diameter 0.15 units on the XY plane
base_diameter = 0.15
base_height = 0.0375
rectangle_length = 0.691425
rectangle_width = 0.093715
rectangle_height = 0.02625
# Create the base cylinder
thermometer = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)
# Calculate position for the rectangle: place its short side tangent to the top of the cylinder
# The rectangle will sit on top, with its width aligned to the cylinder's diameter, and its length extending from the cylinder's edge
rect_origin_x = (base_diameter / 2) + (rectangle_length / 2)
rect_origin_y = 0
rect_origin_z = base_height
# Step 2: Add the rectangle (body of the thermometer)
thermometer = thermometer.union(
    cq.Workplane('XY')
    .transformed(offset=(rect_origin_x, rect_origin_y, rect_origin_z))
    .box(rectangle_length, rectangle_width, rectangle_height, combine=True)
)
# Step 3: (Optional) Rotate assembly to lay thermometer "flat" (e.g., along X axis)
# For proper orientation, rotate about Y axis by 90 degrees so the body is along Z after rotation
thermometer = thermometer.rotate((0,0,0), (0,1,0), 90)
# Export the final solid
result = thermometer
result.val().exportStl("MCTS_with_Const.stl")