import cadquery as cq

cq.Workplane = cq.Workplane
result = (
    cq.Workplane("XY")
    .rect(0.636792,0.56638)
    .faces("<Z")
    .fillet(0.01)
    .workplane(offset=0.099057)
    .rect(0.636792 + 0.113207*2, 0.141509)
    .moveTo(-0.636792/2 - 0.113207, 0)
    .rect(0.636792 + 0.113207*2, 0.141509)
    .moveTo(0.636792/2 + 0.113207, 0)
    .rect(0.636792 + 0.113207*2, 0.141509)
    .combine()
    .extrude(0.099057)
)

# Create a hole in the result
hole = (
    cq.Workplane("XY")
    .circle(0.318396 / 2)
    .extrude(0.099057)
)

# Subtract the hole from the result
result = result.cut(hole)

# Export the result to STL
result.val().exportStl("CTP.stl")