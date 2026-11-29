import cadquery as cq

dd = (cq.Workplane('XY').rect(0.5, 0.433013).fillet(0.0625).extrude(0.125)
           .faces('XY').workplane().circle(0.25).extrude(0.75))
tt = dd.mirror('XY')
final_result = dd.union(tt)
final_result.val().exportStl('CTP.stl')