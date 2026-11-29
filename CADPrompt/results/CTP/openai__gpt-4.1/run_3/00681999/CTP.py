import cadquery as cq

rect_width = 0.75
rect_height = 0.5
rect_depth = 0.25
cutout_size = 0.25

# First, create the base rectangle and extrude it
base = cq.Workplane('XY').rect(rect_width, rect_height).extrude(rect_depth)

# Next, create the cutout as a solid, and translate it on top face
cutout = cq.Workplane('XY').rect(cutout_size, cutout_size).extrude(rect_depth).translate((0, rect_height/2 - cutout_size/2, 0))

# Perform the cut
result = base.cut(cutout)

# Export to STL
result.val().exportStl('CTP.stl')