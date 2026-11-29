import cadquery as cq
length = 0.668421
width = 0.334211
height = 0.668421
diameter = 0.2625
circle_center_x = length / 2
circle_center_y = width / 2
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    .faces("+Z")
    .workplane()
    .center(circle_center_x - length/2, circle_center_y - width/2)
    .hole(diameter)
)
result.val().exportStl("MCTS_with_CoT.stl")