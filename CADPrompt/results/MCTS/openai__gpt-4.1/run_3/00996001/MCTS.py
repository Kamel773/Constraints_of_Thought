import cadquery as cq

# Dimensions
total_height = 0.475
column_width = 0.416667
horizontal_width = 0.083333
hole_diameter = 0.1375

# Define dimensions for the 'table':
# Overall width is (2 * column_width) + horizontal_width
# Depth is chosen to be the same as the column width for symmetry
leg_depth = column_width

# Outer rectangle dimensions:
U_width = 2 * column_width + horizontal_width
U_height = column_width + horizontal_width  # Not used in extrusion

# Create the outer rectangle, then immediately extrude both outer and inner to solids
outer = cq.Workplane("XY").rect(U_width, leg_depth, centered=True).extrude(total_height)
inner = cq.Workplane("XY").rect(horizontal_width, leg_depth, centered=True).extrude(total_height)

# Cut the inner solid from the outer solid to form the U-shape
U_shape = outer.cut(inner)

# Add the circular hole at the center of the horizontal section (the 'tabletop').
# The horizontal section is at the 'top' face (Z = total_height)
# Use centerOption='CenterOfMass' to center the workplane on the face
U_shape = (
    U_shape
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(hole_diameter)
)

# Export as STL
U_shape.val().exportStl("MCTS.stl")