import cadquery as cq
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357
rect_length = length - width
wp = cq.Workplane('XY')
profile = wp.rect(rect_length, width)
profile = profile.union(
    cq.Workplane('XY').center(rect_length/2, 0).circle(width/2).extrude(0.001)
)
profile = profile.union(
    cq.Workplane('XY').center(-rect_length/2, 0).circle(width/2).extrude(0.001)
)
result = profile.extrude(thickness)
hole_offset = rect_length/2
hole_centers = [
    (hole_offset, 0),
    (-hole_offset, 0)
]
result = result.faces('>Z').workplane().pushPoints(hole_centers).hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")