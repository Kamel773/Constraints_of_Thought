import cadquery as cq
col_width = 0.416667
horiz_width = 0.083333
height = 0.475
hole_dia = 0.1375
outer_width = col_width * 2 + horiz_width
outer_height = col_width
pts = [
    (-outer_width/2, 0),
    (-outer_width/2, outer_height),
    (-outer_width/2 + col_width, outer_height),
    (-outer_width/2 + col_width, horiz_width),
    (outer_width/2 - col_width, horiz_width),
    (outer_width/2 - col_width, outer_height),
    (outer_width/2, outer_height),
    (outer_width/2, 0),
    (-outer_width/2, 0)
]
result = (
    cq.Workplane("XY")
    .polyline(pts).close()
    .extrude(height)
)
# The top face is at Z=height, so select ">Z"
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .moveTo(0, horiz_width / 2)
    .hole(hole_dia)
)
result.val().exportStl("MCTS_with_Const.stl")