from cadquery import cq

cq.Workplane('XY').circle(0.166071 / 2).extrude(0.242143).union(
    cq.Workplane('XY').circle(0.364285 / 2).extrude(0.321568).translate((0, 0, 0.242143))
).val().exportStl("CoT_RS.stl")