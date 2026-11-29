import cadquery as cq

rect_width = 0.75
rect_height = 0.5
rect_depth = 0.25
cutout_size = 0.25

# Create the main solid and extrude
result = (
    cq.Workplane('XY')
    .rect(rect_width, rect_height)
    .extrude(rect_depth)
)

# Calculate vertical center position for cutout
cutout_top_y = rect_height / 2
cutout_bottom_y = 0
cutout_center_y = (cutout_top_y + cutout_bottom_y) / 2

# Make the cutout by subtracting the cutout square, centered properly
result = (
    result
    .faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .center(0, cutout_center_y - rect_height / 2)
    .rect(cutout_size, cutout_size)
    .cutBlind(-rect_depth)
)

result.val().exportStl('CTP.stl')