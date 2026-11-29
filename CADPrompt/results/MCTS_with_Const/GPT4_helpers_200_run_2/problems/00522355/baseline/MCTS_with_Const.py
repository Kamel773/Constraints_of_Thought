import cadquery as cq

# Parameters
outer_diameter = 0.533654
wall_thickness = 0.017308
height = 0.75
bottom_hole_diameter = 0.090144
bottom_hole_depth = 0.034616

# Create hollow cylinder
inner_diameter = outer_diameter - 2 * wall_thickness
outer_radius = outer_diameter / 2
inner_radius = inner_diameter / 2

result = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .circle(inner_radius)
    .extrude(height)
)

# Close the bottom with a disk
result = (
    result
    .faces("<Z").workplane(centerOption="CenterOfBoundBox")
    .circle(inner_radius)
    .extrude(wall_thickness)
)

# Cut a tiny hollow circle (hole) in the center of the bottom
result = (
    result
    .faces("<Z").workplane(centerOption="CenterOfBoundBox")
    .hole(bottom_hole_diameter, bottom_hole_depth)
)

result.val().exportStl("MCTS_with_Const.stl")