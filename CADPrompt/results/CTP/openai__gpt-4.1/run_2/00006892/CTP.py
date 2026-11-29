import cadquery as cq

l = 1.5
w = 0.52105
h = 0.15789
d = (l / 2) + 2 * 0.067116
r = d / 2

# Create the initial box
result = (
    cq.Workplane('XY')
    .box(l, w, h)
)

# Create the revolved shape on a valid co-planar face (the top face of the box, '+Z')
profile = (
    result.faces('>Z')  # Select top face (co-planar)
    .workplane(centerOption='CenterOfMass')
    .center(0, 0)
    .moveTo(0, 0)
    .radiusArc((r, 0), r)   # <-- Second argument should be a float radius, not a point
    .close()
    .revolve(angleDegrees=180, axisStart=(0, 0, 0), axisEnd=(1, 0, 0))
    .translate((0, 0, h / 2)) # Move it on top
)

# Combine the box and the revolved feature
result = result.union(profile)

# Cut a cylinder through the object
result = result.cut(
    cq.Workplane('YZ')
    .center(0, 0, h/2)
    .circle(r)
    .extrude(l, both=True)
)

# Export to STL
result.val().exportStl('CTP.stl')