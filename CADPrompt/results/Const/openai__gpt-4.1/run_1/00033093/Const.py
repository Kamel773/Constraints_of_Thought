import cadquery as cq

# Parameters
length = 1.16102  # X direction
width = 0.0729    # Y direction
height = 1.5      # Z direction
diameter_holes = 0.072899
radius_holes = diameter_holes / 2

# Plate creation (centered at origin)
plate = (
    cq.Workplane('XY')
    .box(length, width, height, centered=(True, True, True))
)

# Hole positions (relative to plate center)
# Left hole: 0.252909 from left edge, right hole: 0.127776 from right edge
# Both are centered in Y (width direction), and 0.595655 from top surface
# In CadQuery, Z=0 is the center of the plate
# So, Z = 0.5*height - vertical_offset (down from top)

center_x_left_hole  = -0.5 * length + 0.252909
center_x_right_hole =  0.5 * length - 0.127776
center_y = 0
center_z = 0.5 * height - 0.595655

# Create the two holes as cylinders
hole_length = width + 2*radius_holes  # ensure the cylinder passes completely through the plate

# Left hole
left_hole = (
    cq.Workplane('XY')
    .transformed(offset=(center_x_left_hole, center_y, center_z), rotate=(0, 90, 0))
    .circle(radius_holes)
    .extrude(hole_length, both=True)
)

# Right hole
right_hole = (
    cq.Workplane('XY')
    .transformed(offset=(center_x_right_hole, center_y, center_z), rotate=(0, 90, 0))
    .circle(radius_holes)
    .extrude(hole_length, both=True)
)

# Subtract the holes from the plate
result = plate.cut(left_hole).cut(right_hole)

# Export to STL
result.val().exportStl("Const.stl")