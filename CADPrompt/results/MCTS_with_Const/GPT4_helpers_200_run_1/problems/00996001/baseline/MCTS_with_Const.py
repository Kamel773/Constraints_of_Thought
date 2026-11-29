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
# Select only the top face (Z = height)
top_face_selector = "<Z"
# The hole should be placed at X=0, Y=horiz_width/2 on the top face
hole_center_2d = (0, horiz_width / 2)
result = (
    result.faces(top_face_selector)
    .workplane(centerOption="CenterOfMass")
    .moveTo(hole_center_2d[0], hole_center_2d[1])
    .hole(hole_dia)
)
result.val().exportStl("MCTS_with_Const.stl")