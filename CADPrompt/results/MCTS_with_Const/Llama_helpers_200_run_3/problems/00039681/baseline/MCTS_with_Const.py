import cadquery as cq
result = (
    cq.Workplane("XY")
    .circle(0.1660715).extrude(0.242143)
    .faces("<Z").workplane()
    .circle(0.3642855).extrude(0.321568)
).val()
result.exportStl("MCTS_with_Const.stl")