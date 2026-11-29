import cadquery as cq

# Dimensions
column_width = 0.416667
horizontal_width = 0.083333
extrude_height = 0.475
hole_diameter = 0.1375
column_spacing = column_width + horizontal_width

table_height = extrude_height
# The thin connector at the top
table_top_thickness = horizontal_width

left_x = -(column_spacing / 2)
right_x = (column_spacing / 2)
col_w = column_width
col_h = extrude_height - table_top_thickness

# Build all 2D shapes on a single workplane before extruding
all_2d = (
    cq.Workplane('XY')
    # Left column
    .rect(col_w, col_h).translate((left_x + col_w / 2, col_h / 2, 0))
    # Right column
    .rect(col_w, col_h).translate((right_x - col_w / 2, col_h / 2, 0))
    # Table top connector
    .rect(column_spacing, table_top_thickness).translate((0, col_h + table_top_thickness / 2, 0))
)

# Extrude the combined 2D profiles to create solid
result = all_2d.union().extrude(table_height)

# Add the hole in the center of the top face
result = result.faces('>Z').workplane().hole(hole_diameter)

# Export to STL
result.val().exportStl('CTP.stl')