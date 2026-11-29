from cadquery import cq

cq.Workplane("XY").circle(0.2351695).extrude(0.75).faces(">Z").workplane().center(0, -0.247881).circle(0.076271).extrude(0.082627).faces(">Z").workplane().center(0, 0).circle(0.037991).extrude(0.190678).rotate(cq.Vector(0,1,0), -90, center=(0,0,0)).val().exportStl("CoT_RS.stl")