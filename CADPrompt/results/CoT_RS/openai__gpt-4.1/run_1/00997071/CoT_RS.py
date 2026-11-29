import cadquery as cq

# Dimensions
main_length = 0.636792
main_width = 0.56638
extrude_height = 0.099057

side_rect_length = main_length + 0.113207*2  # 0.863206
side_rect_width = 0.141509
side_rect_offset = (main_width/2 + side_rect_width/2)  # Distance from center to center of side rects

hole_diameter = 0.318396

# Start with main rectangle
result = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(extrude_height)
)

# Add side rectangles (one on +Y, one on -Y)
for y in [side_rect_offset, -side_rect_offset]:
    side = (
        cq.Workplane("XY")
        .center(0, y)
        .rect(side_rect_length, side_rect_width)
        .extrude(extrude_height)
    )
    result = result.union(side)

# Cut center hole
result = (
    result
    .faces('>Z').workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")
