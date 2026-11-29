import cadquery as cq
# Start with a rectangle, extrude to create a solid.
result = (
    cq.Workplane('XY')
    .rect(0.982759, 0.124138)
    .extrude(0.827586)
    # Cut the first slot
    .cut(
        cq.Workplane('XY')
        .rect(0.444828, 0.124138)
        .extrude(0.827586)
        .translate((-(0.982759-0.444828)/2, 0, 0))
    )
    # Cut the second slot
    .cut(
        cq.Workplane('XY')
        .rect(0.444828, 0.124138)
        .extrude(0.827586)
        .translate(((0.982759-0.444828)/2, 0, 0))
    )
    # Translate the result in Z as per original code
    .translate((0, 0, 0.077586))
)

result.val().exportStl('CoV.stl')