import cadquery as cq

length = 0.668421
width = 0.334211
height = 0.668421
circle_dia = 0.2625

radius = circle_dia / 2
circle_center_x = (length / 2) - radius
circle_center_y = (width / 2) - radius

profile = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    .faces(">Z")
    .workplane()
    .center(circle_center_x, circle_center_y)
    .hole(circle_dia)
)

profile.val().exportStl("MCTS_with_CoT.stl")