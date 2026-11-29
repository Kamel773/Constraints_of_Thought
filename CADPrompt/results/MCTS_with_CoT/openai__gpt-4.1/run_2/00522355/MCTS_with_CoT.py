import cadquery as cq
outer_diameter = 0.533654
wall_thickness = 0.017308
height = 0.75
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616
fillet_radius = 0.004
inner_diameter = outer_diameter - 2 * wall_thickness
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)
result = (
    result
    .faces("<Z")
    .workplane()
    .circle(inner_diameter / 2)
    .extrude(-wall_thickness)
)
depth = min(bottom_hole_depth, wall_thickness)
result = (
    result
    .faces("<Z")
    .workplane()
    .hole(bottom_hole_diameter, depth)
)
edges_to_fillet = result.faces("<Z").edges()
result = edges_to_fillet.fillet(fillet_radius)
result.val().exportStl("MCTS_with_CoT.stl")