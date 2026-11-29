import cadquery as cq
width = 0.333333
height = 0.083333
length = 0.666667
thickness = 0.083333
fillet_radius = 0.02
hole_diameter = 0.05
hole_offset_edge = 0.07
wp = cq.Workplane('XY')
profile = (
    wp.polyline([
        (0, 0),
        (0, height + length),
        (height, height + length),
        (height, height),
        (width, height),
        (width, 0),
        (0, 0)
    ]).close()
)
bracket = profile.extrude(thickness)
bracket = bracket.edges().fillet(fillet_radius)
hole1_center = (width/2, height + length - hole_offset_edge, thickness/2)
hole2_center = (width - hole_offset_edge, height/2, thickness/2)
bracket = (
    bracket.faces('>Z').workplane()
    .pushPoints([(hole1_center[0], hole1_center[1])])
    .hole(hole_diameter)
)
bracket = (
    bracket.faces('>Z').workplane()
    .pushPoints([(hole2_center[0], hole2_center[1])])
    .hole(hole_diameter)
)
bracket.val().exportStl("MCTS_with_CoT.stl")