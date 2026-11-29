import cadquery as cq

l = 1.49973
w = 0.16071
t = 0.05357
d = 0.080357
r = w / 2

# Create the rectangle (main body)
result = cq.Workplane('XY').rect(l - w, w)

# Add left circle
result = result.union(
    cq.Workplane('XY').center(-l/2 + w/2, 0).circle(r).extrude(t)
)

# Add right circle
result = result.union(
    cq.Workplane('XY').center(l/2 - w/2, 0).circle(r).extrude(t)
)

# Extrude the main body (rectangle)
result = result.extrude(t)

# Drill the holes
result = result.faces('>Z').workplane().pushPoints([
    (-l/2 + w/2, 0),
    (l/2 - w/2, 0)
]).hole(d)

# Export to STL
result.val().exportStl('CTP.stl')