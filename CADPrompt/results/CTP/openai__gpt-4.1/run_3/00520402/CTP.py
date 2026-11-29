import cadquery as cq

# Create the main body
result = (
    cq.Workplane('XY')
    .circle(0.078575/2)
    .extrude(0.75/2)
    .faces('>Z')
    .workplane()
    .circle(0.078575/2)
    .circle(0.058318/2)
    .extrude(-0.75)
)

# Create the semi-cylindrical cut
# Correct the threePointArc usage: points must not be colinear and must form a valid arc
# For a semicircle (on 'YZ'), use endpoints at (0, y) and (0, -y), with the arc passing through (r, 0) or (-r, 0).
# We'll use (0, r) -> (r, 0) -> (0, -r) for a semicircular profile
r = 0.078654 / 2
semi = (
    cq.Workplane('YZ')
    .moveTo(0, r)
    .threePointArc((r, 0), (0, -r))
    .close()
    .extrude(0.078575*2)
)

# Cut the semi-cylindrical shape from the main body
result = result.cut(semi)

# Export the result to STL
result.val().exportStl('CTP.stl')