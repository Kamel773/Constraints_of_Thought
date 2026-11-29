import cadquery as cq

cq.Workplane("XY").moveTo(0,0.42857).lineTo(0.595715,0.42857).lineTo(1.19143, 0).close().extrude(0.085714).faces("<Z").fillet(0.01).faces("<Z").hole(0.047143).faces(">Z").hole(0.047143).val().exportStl("CoV.stl")