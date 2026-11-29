import cadquery as cq

outer_diameter = 0.07812
inner_diameter = 0.046741
height = 0.75
z_offset = height / 2

result = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .extrude(height)
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .hole(inner_diameter)
    .translate((0, 0, z_offset))
)

result.val().exportStl("MCTS_with_CoT.stl")