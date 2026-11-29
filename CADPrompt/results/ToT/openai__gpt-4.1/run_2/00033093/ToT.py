import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
dia = 0.072899
radius = dia / 2

# Hole positions
left_hole_offset = 0.252909  # from left edge
right_hole_offset = 0.127776 # from right edge
vertical_offset = 0.595655   # from top edge

# Calculate Y center (short direction)
y_center = width / 2

# Calculate X positions for holes
left_hole_x = left_hole_offset
right_hole_x = length - right_hole_offset

# Hole center Y position (from bottom, since origin is at lower left)
hole_y = width / 2  # since the plate is thin, center the holes in width

# Hole center Z position (from bottom)
hole_z = height - vertical_offset

# Create the base plate
result = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(False, False, False))
    # Left hole
    .faces(">Z").workplane(origin=(0,0,height))
    .pushPoints([
        (left_hole_x, hole_y)
    ])
    .hole(dia, height)
    # Right hole
    .faces(">Z").workplane(origin=(0,0,height))
    .pushPoints([
        (right_hole_x, hole_y)
    ])
    .hole(dia, height)
)

# Export to STL
result.val().exportStl("ToT.stl")