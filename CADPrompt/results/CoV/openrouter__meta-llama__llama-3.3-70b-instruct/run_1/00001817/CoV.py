import cadquery as cq

cq.Workplane('XY').box(1.20302, 0.55872, 0.020134).union(
    cq.Workplane('XY').box(0.060403, 0.060403, 0.75).translate((0, 0, 0.75))
).union(
    cq.Workplane('XY').box(0.060403, 0.060403, 0.75).translate((1.20302-0.060403, 0, 0.75))
).union(
    cq.Workplane('XY').box(0.060403, 0.060403, 0.75).translate((0, 0.55872-0.060403, 0.75))
).union(
    cq.Workplane('XY').box(0.060403, 0.060403, 0.75).translate((1.20302-0.060403, 0.55872-0.060403, -0.75))
).val().exportStl('CoV.stl')