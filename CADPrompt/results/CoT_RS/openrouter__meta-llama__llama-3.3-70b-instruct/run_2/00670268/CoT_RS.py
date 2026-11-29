from cadquery import cq

cq.Workplane("XY").circle(0.2351695).extrude(0.75).faces("<Z").workplane().center(-0.247881,0).circle(76271).extrude(0.082627).faces("<Z").workplane().center(0, 0).circle(0.0379905).extrude(0.190678).combine().rotate(cq.Vector(0, 1, 0), -90).val().exportStl("CoT_RS.stl")