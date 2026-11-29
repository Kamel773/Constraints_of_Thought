import cadquery as cq

length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357

rect_length = length - width
rect_width = width
radius = width / 2

wp = cq.Workplane('XY')

profile = (
    wp.moveTo(-rect_length/2, -rect_width/2)
      .hLine(rect_length)
      .threePointArc((rect_length/2 + radius, 0), (rect_length/2, rect_width/2))
      .hLine(-rect_length)
      .threePointArc((-rect_length/2 - radius, 0), (-rect_length/2, -rect_width/2))
      .close()
)

result = profile.extrude(thickness)

hole_centers = [
    (rect_length/2 + 0, 0),
    (-rect_length/2 + 0, 0)
]

result = result.faces('>Z').workplane().pushPoints(hole_centers).hole(hole_dia)

result.val().exportStl("MCTS_with_Const.stl")
