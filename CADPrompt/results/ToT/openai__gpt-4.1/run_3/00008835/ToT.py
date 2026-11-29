import cadquery as cq

result = (
    cq.Workplane("XY")
    .rect(0.02812, 0.02812)
    .extrude(0.75)
)

result.val().exportStl("ToT.stl")