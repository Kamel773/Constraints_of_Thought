import cadquery as cq
cyl_diameter = 1.498046
cyl_height = 0.6
hole_diameter = 0.748126
channel_length = 0.188827
channel_width = cyl_diameter / 2
channel_depth = cyl_height
channel_padding = 0.142454
channel_cylinder_edge = cyl_diameter / 2
channel_offset = channel_cylinder_edge + channel_padding + channel_length / 2

# The 'center' keyword is not supported in cq.Workplane.box(). Instead use .box(length, width, height, centered) where 'centered' is either True or False, or a tuple
# Here, we replace 'center=(True,True,False)' with 'centered=(True,True,False)'
result = (
    cq.Workplane('XY')
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
    .faces('>Z')
    .workplane()
    .hole(hole_diameter)
    .union(
        cq.Workplane('XY')
        .box(channel_length, channel_width, channel_depth, centered=(True, True, False))
        .translate((channel_offset, 0, 0))
    )
)
result.val().exportStl('CTP.stl')