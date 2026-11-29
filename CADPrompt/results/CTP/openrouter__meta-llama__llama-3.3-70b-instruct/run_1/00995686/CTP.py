import cadquery as cq

# Create a workplane and draw a rectangle
result = (
    cq.Workplane('XY')
    .rect(0.702675, 0.75)
    .extrude(0.702675)
)

# Cut a circle from the rectangle
result = result.cut(
    cq.Workplane('XY').circle(0.702675 / 2).extrude(0.702675)
)

# Cut another rectangle from the result
result = result.cut(
    cq.Workplane('XY').rect(0.25, 0.25).extrude(0.702675)
)

# Export the result to an STL file
result.val().exportStl('CTP.stl')