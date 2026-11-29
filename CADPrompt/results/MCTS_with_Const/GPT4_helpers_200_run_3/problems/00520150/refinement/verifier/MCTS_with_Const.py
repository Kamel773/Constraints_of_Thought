import cadquery as cq
length = 0.75
width = 0.75
height = 0.1875
thickness = 0.25
# Create L profile as a wire
l_shape = (
    cq.Workplane('XY')
    .moveTo(0, 0)
    .lineTo(length, 0)
    .lineTo(length, thickness)
    .lineTo(thickness, thickness)
    .lineTo(thickness, width)
    .lineTo(0, width)
    .close()
)
# Extrude to height
result = l_shape.extrude(height)
result.val().exportStl("MCTS_with_Const.stl")