import cadquery as cq

L1 = 1.40217
W1 = 0.062517
H = 0.75
L2 = 1.27174
W2 = 0.103421
B3 = 1.33696
delta = 0.04
T3 = B3 - delta
H3 = 0.75

# The 'rect' function does not accept 'center' as a keyword argument.
# By default, rectangles are centered at the origin in CadQuery.
# So remove 'center=True'.

result = (
    cq.Workplane('XY')
    .rect(L1, W1)
    .extrude(H)
    .faces('>Z')
    .workplane()
    .rect(L2, W2)
    .extrude(H)
    .faces('>Z')
    .workplane()
    .polyline([
        (-B3/2, -H3/2), (B3/2, -H3/2), (T3/2, H3/2), (-T3/2, H3/2), (-B3/2, -H3/2)
    ])
    .close()
    .extrude(H3)
)

result.val().exportStl('CTP.stl')