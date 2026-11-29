import cadquery as cq

# Parameters from constraints
U_width = 1.0
U_height = 0.475
column_width = 0.416667
horizontal_width = 0.083333
extrusion_depth = U_height
hole_diameter = 0.1375

# Derived positions
left_column_x = 0
right_column_x = U_width - column_width
column_height = U_height
horizontal_x_start = column_width
horizontal_x_end = U_width - column_width
horizontal_span = horizontal_x_end - horizontal_x_start
horizontal_y = 0
horizontal_height = horizontal_width

# Start a blank workplane for combining all shapes
result = cq.Workplane("XY")

# Add left column (extrude immediately to get solids, so .union() works)
left_col = (
    cq.Workplane("XY")
    .rect(column_width, column_height)
    .translate((left_column_x + column_width / 2, column_height / 2))
    .extrude(extrusion_depth)
)
# Add right column
right_col = (
    cq.Workplane("XY")
    .rect(column_width, column_height)
    .translate((right_column_x + column_width / 2, column_height / 2))
    .extrude(extrusion_depth)
)
# Add horizontal base
horiz_base = (
    cq.Workplane("XY")
    .rect(horizontal_span, horizontal_height)
    .translate((U_width / 2, horizontal_height / 2))
    .extrude(extrusion_depth)
)

# Combine all solids into one using union
result = left_col.union(right_col).union(horiz_base)

# Calculate position for the hole (center of horizontal section, top face)
hole_center_x = U_width / 2
hole_center_y = horizontal_height / 2  # Center of the horizontal section in Y
hole_center_z = extrusion_depth  # Top face after extrusion

# Create the hole on the top face of the horizontal section
solid = (
    result.faces(
        cq.selectors.BoxSelector(
            (horizontal_x_start, horizontal_y, extrusion_depth - 0.01),
            (horizontal_x_end, horizontal_y + horizontal_height, extrusion_depth + 0.01)
        )
    )
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
)

# Export the final solid as STL
solid.val().exportStl("Const.stl")