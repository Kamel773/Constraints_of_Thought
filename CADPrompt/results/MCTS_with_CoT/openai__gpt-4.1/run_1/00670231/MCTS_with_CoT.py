import cadquery as cq
length = 0.9
width = 1.5
height = 0.75
hole_diameter = 0.45
offset_left = 0.075
hole_center_x = -(length/2) + offset_left
hole_center_y = 0
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
    .faces('>Z')
    .workplane()
    .center(hole_center_x, hole_center_y)
    .hole(hole_diameter)
)
result.val().exportStl("MCTS_with_CoT.stl")