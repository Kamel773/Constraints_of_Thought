import cadquery as cq

# Plate dimensions
length = 1.5
width = 0.017559
height = 0.546823

# Hole parameters
hole_diameter = 0.301003
hole_radius = hole_diameter / 2.0
hole_count = 3
hole_spacing = hole_diameter + 0.050167

# Hole positioning offsets
first_hole_offset_x = 0.446488
first_hole_offset_y = 0.050167

# The plate is created in the XY plane, with the lower-left corner at (0, 0)
plate = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(False, False, False))
)

# Calculate the Y position for the holes (from the top edge)
# Since the plate is built from Z=0, Y=0 is bottom edge, so top edge is at width
# The holes are near the "top left corner", so from the top edge we move down
hole_center_y = width - first_hole_offset_y

# All holes are aligned along the X-axis, starting from the first offset
hole_centers = [
    (first_hole_offset_x + i * hole_spacing, hole_center_y)
    for i in range(hole_count)
]

# Cut the holes through the plate
for x, y in hole_centers:
    plate = (
        plate.faces('>Z')
        .workplane(centerOption="CenterOfMass")
        .transformed(offset=(x, y, 0))
        .hole(hole_diameter, height)
    )

# Rotate the final part 180 degrees about the Z axis (centered at origin)
plate = plate.rotate((0, 0, 0), (0, 0, 1), 180)

# Export to STL
plate.val().exportStl("Const.stl")