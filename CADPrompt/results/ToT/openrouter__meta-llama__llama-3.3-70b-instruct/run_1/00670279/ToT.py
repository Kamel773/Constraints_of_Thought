from cadquery import cq

cq = cq
# Create a workplane at the origin
workplane = cq.Workplane("XY").tag("base")

# Create the cylindrical ring
ring = (
    workplane
    .circle(1.5 / 2)
    .extrude(0.26068)
    .faces(">Z").fillet(0.01)
    .cut(
        workplane
        .circle((1.5 - 2 * 0.013033) / 2)
        .extrude(0.26068)
    )
)

# Export the ring as an STL file
ring.val().exportStl("ToT.stl")