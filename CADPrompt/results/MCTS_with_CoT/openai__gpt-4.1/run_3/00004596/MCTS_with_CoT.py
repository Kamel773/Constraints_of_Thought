import cadquery as cq
outer_diameter = 0.75
inner_diameter = 0.3125
length = 1.5
outer_radius = outer_diameter / 2
inner_radius = inner_diameter / 2
result = (
    cq.Workplane("YZ")
    .circle(outer_radius)
    .extrude(length)
    .faces("<X").workplane(centerOption="CenterOfMass")
    .circle(inner_radius)
    .cutThruAll()
)
# Clean the solid (if desired) before export
result = result.clean()
result.val().exportStl("MCTS_with_CoT.stl")