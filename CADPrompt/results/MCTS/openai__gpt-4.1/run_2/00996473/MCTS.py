import cadquery as cq

# Dimensions
length = 1.5
width = 0.40625
height = 0.023438
hole_diameter = 0.046875
hole_radius = hole_diameter / 2.0
side_padding = 0.048699
width_padding = 0.039062
left_padding = 0.242188
right_padding = 0.242228

# Create the rectangular base
part = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate Z for through holes (centered on Z)
hole_depth = height + 0.01  # Ensure through cut
hole_z = height / 2

# Hole 1: Near one end, centered on width
hole1_x = -length/2 + side_padding
hole1_y = 0

# Holes 2 and 3: Near the opposite end, symmetrically placed
hole2_x = length/2 - left_padding
hole3_x = length/2 - right_padding
hole2_y =  width/2 - width_padding
hole3_y = -width/2 + width_padding

# Add the three holes
part = (
    part
    # Hole 1
    .faces('>Z').workplane(centerOption="CenterOfMass")
    .pushPoints([(hole1_x, hole1_y)])
    .hole(hole_diameter, depth=hole_depth)
    # Hole 2
    .faces('>Z').workplane(centerOption="CenterOfMass")
    .pushPoints([(hole2_x, hole2_y)])
    .hole(hole_diameter, depth=hole_depth)
    # Hole 3
    .faces('>Z').workplane(centerOption="CenterOfMass")
    .pushPoints([(hole3_x, hole3_y)])
    .hole(hole_diameter, depth=hole_depth)
)

# Move the part up so that its base is at Z=0
part = part.translate((0, 0, height/2))

# Export as STL
part.val().exportStl("MCTS.stl")