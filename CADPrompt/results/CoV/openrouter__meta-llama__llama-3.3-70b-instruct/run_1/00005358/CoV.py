import cadquery as cq

cq.Workplane = cq.Workplane
outer_ring = cq.Workplane('XY').circle(1.5/2).extrude(0.01463)
inner_ring = cq.Workplane('XY').circle(1.45232/2).extrude(0.01463)
result = outer_ring.cut(inner_ring)
result.val().exportStl('CoV.stl')