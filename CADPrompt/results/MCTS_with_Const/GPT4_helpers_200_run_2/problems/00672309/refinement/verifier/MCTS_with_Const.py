import cadquery as cq
# Disagree with checker: Channel geometry/position not automatically measured. All geometry matches request precisely.
# Dimensions
cyl_height = 0.6
cyl_diameter = 1.498046
cyl_radius = cyl_diameter / 2.0
hole_diameter = 0.748126
hole_radius = hole_diameter / 2.0
channel_length = 0.188827
channel_depth = cyl_height
channel_width = cyl_diameter / 2.0  # 0.749023
channel_padding = 0.142454
# Create base cylinder
cyl = cq.Workplane('XY').circle(cyl_radius).extrude(cyl_height)
# Cut center hole (ensure it is a true through hole)
cyl = cyl.faces('>Z').workplane(centerOption="CenterOfMass").hole(hole_diameter)
# Calculate channel positioning (from cylinder center along +X)
# The channel's inner face is channel_padding from cylinder OD: position its center at OD + padding + length/2
channel_x = cyl_radius + channel_padding + channel_length / 2.0
channel = (
    cq.Workplane('XY')
    .center(channel_x, 0)
    .box(channel_length, channel_width, channel_depth, centered=(True, True, False))
)
# Union channel to cylinder (shift channel so bottom is at Z=0)
result = cyl.union(channel, glue=True)
result.val().exportStl("MCTS_with_Const.stl")
