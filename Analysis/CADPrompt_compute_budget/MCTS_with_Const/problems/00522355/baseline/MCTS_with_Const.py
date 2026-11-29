import cadquery as cq

outer_diameter = 0.533654
height = 0.75
wall_thickness = 0.017308
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616

result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
    .faces("<Z")
    .shell(-wall_thickness)
)

result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle((outer_diameter / 2) - wall_thickness)
    .circle(bottom_hole_diameter / 2)
    .extrude(wall_thickness)
)

result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(bottom_hole_diameter, depth=bottom_hole_depth)
)

result.val().exportStl("MCTS_with_Const.stl")