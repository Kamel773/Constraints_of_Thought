import cadquery as cq

# Create the base workplane
result = cq.Workplane('XY').rect(0.448905, 0.75).extrude(0.136861)

# Create a workplane to cut out a rectangle from the base
cut_rect = cq.Workplane('XY').rect(0.1, 0.1).translate((0.2, 0.2))

# Cut out the rectangle from the base
result = result.cut(cut_rect)

# Export the result to an STL file
result.val().exportStl('CTP.stl')