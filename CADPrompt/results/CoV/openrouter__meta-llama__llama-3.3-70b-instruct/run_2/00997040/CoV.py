import cadquery as cq

cq.Workplane('XY').rect(0.75,0.0018).union(
    cq.Workplane('XY').rect(0.021, 0.021).translate((0.75- 0.021,0, 0))
).union(
    cq.Workplane('XY').rect(0.0192, 0.0192).translate((0.75-0.021, 0.021, 0))
).extrude(0.84).val().exportStl('CoV.stl')