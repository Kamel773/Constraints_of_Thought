import cadquery as cq

length = 1.5
width = 0.40625
height = 0.023438
hole_diameter = 0.046875
side_padding = 0.048699
width_padding = 0.039062
right_padding = 0.242228

# Calculate hole positions
hole1_x = -(length / 2) + side_padding
hole1_y = 0
hole2_x = (length / 2) - right_padding
hole2_y = (width / 2) - width_padding
hole3_x = (length / 2) - right_padding
hole3_y = -(width / 2) + width_padding

# Build model
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
    .faces('>Z')  # Only select the top face after extrusion
    .workplane(centerOption='CenterOfMass')
    .pushPoints([(hole1_x, hole1_y), (hole2_x, hole2_y), (hole3_x, hole3_y)])
    .hole(hole_diameter)
)

# Shift model so base is at z=0
result = result.translate((0, 0, height / 2))

result.val().exportStl('CTP.stl')