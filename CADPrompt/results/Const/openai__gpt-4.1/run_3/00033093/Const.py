import cadquery as cq

# Parameters
length = 1.16102
width = 0.0729
height = 1.5

hole_diameter = 0.072899
hole_radius = hole_diameter / 2.0

# Calculate plate center offsets for hole positioning
half_length = length / 2.0
half_height = height / 2.0

# Left hole position (from left edge & top surface)
left_hole_offset_x = 0.252909  # from left edge
left_hole_x = -half_length + left_hole_offset_x
left_hole_y = 0  # centered along width
left_hole_z = half_height - 0.595655  # from top surface down

# Right hole position (from right edge & top surface)
right_hole_offset_x = 0.127776  # from right edge
right_hole_x = half_length - right_hole_offset_x
right_hole_y = 0
right_hole_z = half_height - 0.595655

# Create base plate
plate = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, True))
)

# Fix: Workplane selection on appropriate face (left and right vertical faces)
# Select the left face (min X face)
plate = (
    plate.faces("<X").workplane(centerOption="CenterOfMass")
    .center(0, left_hole_z)  # Y is vertical in this face
    .hole(hole_diameter, depth=width + 2 * hole_diameter)
)

# Select the right face (max X face)
plate = (
    plate.faces(">X").workplane(centerOption="CenterOfMass")
    .center(0, right_hole_z)
    .hole(hole_diameter, depth=width + 2 * hole_diameter)
)

# Export to STL
plate.val().exportStl("Const.stl")