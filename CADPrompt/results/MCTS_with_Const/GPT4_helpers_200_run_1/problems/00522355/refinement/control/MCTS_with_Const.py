import cadquery as cq

outer_dia = 0.533654
wall_thickness = 0.017308
height = 0.75
bottom_hole_dia = 0.090144
bottom_hole_depth = 0.034616

inner_dia = outer_dia - 2 * wall_thickness

# Create hollow cylinder
result = (
    cq.Workplane('XY')
    .circle(outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(height)
)

# Create full bottom cap that closes the entire bottom (outer diameter)
bottom_cap = (
    cq.Workplane('XY')
    .circle(outer_dia / 2)
    .extrude(wall_thickness)
)

# Move bottom cap to Z=0
result = bottom_cap.union(result.translate((0, 0, wall_thickness)))

# Cut tiny hollow circle (hole) in center of the bottom, starting from bottom face
result = (
    result.faces("<Z").workplane(centerOption="CenterOfMass")
    .hole(bottom_hole_dia, bottom_hole_depth)
)

result.val().exportStl("MCTS_with_Const.stl")
