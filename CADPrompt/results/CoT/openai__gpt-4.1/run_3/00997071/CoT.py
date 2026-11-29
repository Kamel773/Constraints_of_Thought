import cadquery as cq

# Dimensions
main_length = 0.636792
main_width = 0.56638
extrude_height = 0.099057
side_rect_length = main_length + 0.113207*2  # 0.863206
side_rect_width = 0.141509
hole_diameter = 0.318396

# Build the 2D profile by combining main and side rectangles
profile = (
    cq.Workplane("XY")
    .rect(main_length, main_width)  # Main rectangle
    .rect(side_rect_length, side_rect_width).translate((0, main_width/2 + side_rect_width/2, 0))
    .rect(side_rect_length, side_rect_width).translate((0, -(main_width/2 + side_rect_width/2), 0))
)

# The above tries to place three rectangles on the same sketch plane, but we want to combine solids.
# Solution: Use unions AFTER extrusion, or better, combine sketches using .add() or .polyline().
# But for rectangles, the most idiomatic way is to use 'union' after extrusion, or use each as a separate Workplane, extrude then combine.

# Correct approach: Build the main and side rectangles as separate solids, extrude, then union.

main_rect = cq.Workplane("XY").rect(main_length, main_width).extrude(extrude_height)
side_rect_top = (
    cq.Workplane("XY")
    .rect(side_rect_length, side_rect_width)
    .translate((0, main_width/2 + side_rect_width/2, 0))
    .extrude(extrude_height)
)
side_rect_bottom = (
    cq.Workplane("XY")
    .rect(side_rect_length, side_rect_width)
    .translate((0, -(main_width/2 + side_rect_width/2), 0))
    .extrude(extrude_height)
)

# Combine all solids into one
solid = main_rect.union(side_rect_top).union(side_rect_bottom)

# Cut central hole
final = solid.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_diameter)

# Export as STL
final.val().exportStl("CoT.stl")
