import cadquery as cq

# Dimensions
main_length = 0.636792
main_width = 0.56638
extrude_height = 0.099057
hole_diameter = 0.318396

# Side rectangle dimensions
side_rect_length = main_length + 0.113207*2  # 0.636792 + 0.226414
side_rect_width = 0.141509

# Create main rectangle (make a solid by extruding)
main_rect = cq.Workplane("XY").rect(main_length, main_width).extrude(extrude_height)

# Create left side rectangle (make a solid and position it)
left_side = (
    cq.Workplane("XY")
    .rect(side_rect_length, side_rect_width)
    .extrude(extrude_height)
    .translate((0, -(main_width/2 + side_rect_width/2), 0))
)

# Create right side rectangle (make a solid and position it)
right_side = (
    cq.Workplane("XY")
    .rect(side_rect_length, side_rect_width)
    .extrude(extrude_height)
    .translate((0, main_width/2 + side_rect_width/2, 0))
)

# Combine all shapes (all are solids now)
profile = main_rect.union(left_side).union(right_side)

# Cut central circular hole
puzzle_piece = profile.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter)

# Export as STL
puzzle_piece.val().exportStl("CoT_RS.stl")
