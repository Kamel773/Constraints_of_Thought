import cadquery as cq
square_size = 0.86802
extrude_height = 0.152284
semi_diameter = square_size
semi_radius = semi_diameter / 2
# Make the square
wp = cq.Workplane('XY').rect(square_size, square_size)
# Cut out the semicircle at the top
wp = (
    wp.extrude(extrude_height)
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .center(0, square_size / 2)
    .circle(semi_radius)
    .cutThruAll()
)
wp.val().exportStl("MCTS_with_CoT.stl")