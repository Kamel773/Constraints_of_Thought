import cadquery as cq
length = 0.448905
width = 0.75
height = 0.136861
hole_length = 0.328467
hole_width = 0.229927
hole_corner_radius = 0.02
hole_spacing = 0.104015
hole_centers_x = [-(hole_length/2 + hole_spacing/2), (hole_length/2 + hole_spacing/2)]
hole_center_y = 0
result = cq.Workplane("XY").rect(length, width).extrude(height)
for cx in hole_centers_x:
    hole = (
        cq.Workplane("XY")
        .center(cx, hole_center_y)
        .rect(hole_length, hole_width)
        .extrude(height)
        .edges()  # Select all edges for fillet
        .fillet(hole_corner_radius)
    )
    result = result.cut(hole)
result.val().exportStl("MCTS_with_Const.stl")