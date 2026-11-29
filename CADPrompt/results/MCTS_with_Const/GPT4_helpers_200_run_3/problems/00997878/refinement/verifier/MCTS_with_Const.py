import cadquery as cq
length = 0.448905
width = 0.224453
height = 0.136861
hole_length = 0.328467
hole_width = 0.229927
hole_corner_radius = 0.02
hole_spacing = 0.104015
block = cq.Workplane("XY").rect(length, width).extrude(height)
hole_centers_x = [-(hole_length/2 + hole_spacing/2), (hole_length/2 + hole_spacing/2)]
holes = (
    cq.Workplane("XY")
    .pushPoints([(x, 0) for x in hole_centers_x])
    .rect(hole_length, hole_width)
    .extrude(height)
    .edges().fillet(hole_corner_radius)
)
result = block.cut(holes)
result.val().exportStl("MCTS_with_Const.stl")