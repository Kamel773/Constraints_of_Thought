import cadquery as cq

# Dimensions
main_length = 0.636792
main_width = 0.56638
extrude_height = 0.099057

side_rect_length = main_length + 0.113207 * 2  # = 0.863206
side_rect_width = 0.141509

hole_diameter = 0.318396

# Create the main rectangle and extrude
result = cq.Workplane("XY").rect(main_length, main_width).extrude(extrude_height)

# Add the two side rectangles (top and bottom, centered on longer edges)
# Top rectangle
side_top = (
    cq.Workplane("XY")
    .rect(side_rect_length, side_rect_width)
    .translate((0, (main_width/2 + side_rect_width/2), 0))
    .extrude(extrude_height)
)
# Bottom rectangle
side_bottom = (
    cq.Workplane("XY")
    .rect(side_rect_length, side_rect_width)
    .translate((0, -(main_width/2 + side_rect_width/2), 0))
    .extrude(extrude_height)
)

# Union all solids
result = result.union(side_top).union(side_bottom)

# Cut the central circular hole
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').hole(hole_diameter)

# Export the result as STL
result.val().exportStl("CoT.stl")
