import cadquery as cq

cq.Workplane('XY').box(0.9375, 1.5, 0.375).union(
    cq.Workplane('XY').rect(0.234375, 0.328125).extrude(0.375).union(
        cq.Workplane('XY').rect(0.9375, 0.328125).extrude(0.375).translate((0.234375,0,0))
    ).translate((0, 1.5 - 0.328125, 0))
).translate((0,0, -0.1875)).val().exportStl('CoV.stl')