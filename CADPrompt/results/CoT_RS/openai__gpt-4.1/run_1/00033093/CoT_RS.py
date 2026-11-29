import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
d_hole = 0.072899
radius_hole = d_hole / 2

# Hole positions (from description)
left_hole_offset = 0.252909  # From left edge
right_hole_offset = 0.127776 # From right edge
y_from_top = 0.595655        # From top edge

# Calculate the Y position of the holes (CadQuery's origin is at the center)
# Plate goes from -length/2 to +length/2 (X), -width/2 to +width/2 (Y)
# For holes, Y direction is width (short edge), X direction is length (long edge)

# Calculate X positions
x_left_hole = -length/2 + left_hole_offset
x_right_hole = length/2 - right_hole_offset

# Calculate Y position (holes are parallel, so same Y)
y_hole = width/2 - y_from_top

# Create the plate
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    # Cut left hole
    .faces("+Z").workplane()
    .pushPoints([(x_left_hole, y_hole), (x_right_hole, y_hole)])
    .hole(d_hole)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")