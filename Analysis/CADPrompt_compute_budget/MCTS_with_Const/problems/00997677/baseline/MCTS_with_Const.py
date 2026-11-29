import cadquery as cq

# Dimensions
base_length = 1.5
base_width = 0.75
base_thickness = 0.034954
col_length = 0.35911
col_width = 0.581568
col_height = 0.699153
margin = 0.055864

# Draw base (centered at origin)
wp = cq.Workplane('XY')
base = wp.rect(base_length, base_width).extrude(base_thickness)

# Calculate positions for columns (symmetrical at each end, margin from edge)
# Along X (length): center of column is at +/-((base_length/2) - (col_length/2) - margin)
col_x = (base_length / 2) - (col_length / 2) - margin
# Along Y (width): centered
col_y = 0

# Place columns on top face of base
columns = (
    base.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(col_x, col_y, 0))
    .rect(col_length, col_width)
    .extrude(col_height)
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .transformed(offset=(-2*col_x, 0, 0))
    .rect(col_length, col_width)
    .extrude(col_height)
)

# Union columns with base
result = base.union(columns)

# Translate so base of columns aligns with bottom of base
# The columns start at Z=base_thickness, so move down by base_thickness
result = result.translate((0, 0, -base_thickness))

# Export final solid as STL
result.val().exportStl("MCTS_with_Const.stl")
