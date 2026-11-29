import cadquery as cq

L = 0.848067
W = 0.197368
D1 = 0.157782
D2 = 0.196626
H = 0.094737
T = 0.04

# Create main rectangle as a solid (extrude instead of just a profile)
base = cq.Workplane('XY').center(0, 0).rect(L, W).extrude(T/2, both=True)

# Add left and right holes as through cuts (place circles and cut through the base)
result = (
    base
    .faces('>Z').workplane(centerOption='CenterOfMass').center(-L/2, 0).hole(D1)
    .faces('>Z').workplane(centerOption='CenterOfMass').center(L/2, 0).hole(D2)
    .faces('>X').workplane(centerOption='CenterOfMass').hole(H)
    .faces('<X').workplane(centerOption='CenterOfMass').hole(H)
)

# Export the result
result.val().exportStl('CTP.stl')