import cadquery as cq

l = 0.75
w = 0.5
h = 0.375
d = 0.5357
r = d / 2

# The error is caused by passing a tuple as the first argument to radiusArc.
# The signature for radiusArc is radiusArc(endPoint: Tuple[float, float], radius: float, ...)
# So the first argument is the endpoint, second is the radius.
# Old: .radiusArc((0, r), (r, 0)) -> tuple incorrectly used as radius
# Fixed: .radiusArc((0, r), r)

result = (
    cq.Workplane('XY')
    .rect(l, w)
    .extrude(h)
    .faces('<<X')
    .workplane(centerOption='CenterOfMass')
    .center(0, 0)
    .moveTo(0, 0)
    .radiusArc((0, r), r)
    .lineTo(-r, 0)
    .close()
    .cutBlind(-h)
)

result.val().exportStl('CTP.stl')