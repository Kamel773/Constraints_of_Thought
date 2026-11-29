import cadquery as cq

# Parameters
len = 1
wid = 0.1
h = 1.25
hole_len = 0.5
hole_wid = wid
hole_h = 0.075
hole_pad = 0.25
trans_x = 0.2
trans_y = 0
trans_z = 0.1

# Create the base solid
result = (
    cq.Workplane('XY')
    .rect(len, wid)
    .extrude(h)
)

# Select only the top face (co-planar!) and move to it
result = (
    result
    .faces('>Z')
    .workplane(centerOption='CenterOfMass', offset=hole_pad)
    .rect(hole_len, hole_wid)
    .cutBlind(hole_h)
)

# Translate the result
result = result.translate((trans_x, trans_y, trans_z))

# Export as STL
result.val().exportStl('CTP.stl')