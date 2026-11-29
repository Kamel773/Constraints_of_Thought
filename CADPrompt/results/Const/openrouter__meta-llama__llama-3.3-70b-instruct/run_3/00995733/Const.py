from cadquery import cq

# Step 1: Create a sketch for the horizontal section of the L-shape
length_horizontal = 0.024896
horizontal_section = cq.Workplane("XY").rect(length_horizontal, 0.01).extrude(0.01)

# Step 2: Draw a spline curve for the vertical section of the L-shape
length_vertical_curve = 0.752339
vertical_curve = (
    cq.Workplane("XY")
    .moveTo(length_horizontal, 0)
    .spline([(length_horizontal + length_vertical_curve / 3, 0.1),
              (length_horizontal + length_vertical_curve * 2 / 3, 0.3),
              (length_horizontal + length_vertical_curve, 0.5)])
    .extrude(0.01)
)

# Step 3: Continue the vertical section with a straight line after the spline curve
length_vertical_straight = 0.1
vertical_straight = (
    cq.Workplane("XY")
    .moveTo(length_horizontal + length_vertical_curve, 0.5)
    .lineTo(length_horizontal + length_vertical_curve + length_vertical_straight, 0.5)
    .extrude(0.01)
)

# Step 4: Combine all sections to form the complete L-shaped 2D sketch
L_shape_2d = (
    cq.Workplane("XY")
    .add(horizontal_section)
    .add(vertical_curve)
    .add(vertical_straight)
)

# Step 5: Extrude the L-shaped sketch to create the 3D object and export as STL
extrude_depth = 0.018672
result = L_shape_2d.extrude(extrude_depth).val()
result.exportStl("Const.stl")