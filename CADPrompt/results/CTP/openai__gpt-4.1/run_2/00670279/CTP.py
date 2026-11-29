import cadquery as cq

outer_diameter = 1.5
height = 0.26068
hole_reduction = 0.013033
inner_diameter = outer_diameter - 2 * hole_reduction

# Corrected: Use .faces('>Y').workplane(centerOption='CenterOfMass') for a single face, not an or expression.
result = (
    cq.Workplane('XZ')
    .circle(outer_diameter / 2)
    .extrude(height)
    .faces('>Y')
    .workplane(centerOption='CenterOfMass')
    .hole(inner_diameter)
)

result.val().exportStl('CTP.stl')