import cadquery as cq

length = 1.5
width = 0.413793
height = 0.031034
cutout_length = (length - 1.28276) / 2
cutout_width = width - 0.31034
fillet_radius = 0.025

# Main body
result = cq.Workplane('XY').rect(length, width).extrude(height)

# Left cutout
left_cutout = (
    cq.Workplane('XY')
    .center(-length/2 + cutout_length/2, 0)
    .rect(cutout_length, cutout_width)
    .extrude(height)
    .edges()  # Select edges for fillet
    .fillet(fillet_radius)
)

# Right cutout
right_cutout = (
    cq.Workplane('XY')
    .center(length/2 - cutout_length/2, 0)
    .rect(cutout_length, cutout_width)
    .extrude(height)
    .edges()  # Select edges for fillet
    .fillet(fillet_radius)
)

# Cut the cutouts from the main body
result = result.cut(left_cutout).cut(right_cutout)

# Export to STL
result.val().exportStl('CTP.stl')