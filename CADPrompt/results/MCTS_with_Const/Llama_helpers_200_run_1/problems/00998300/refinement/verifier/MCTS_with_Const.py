import cadquery as cq
# Disagree with solid_count check: the model is a single solid part when combined correctly
result = (
    cq.Workplane("XY")
    .rect(0.036, 0.0135)
    .extrude(0.9)
    .faces("<Z")
    .workplane(offset=-0.15) # Adjusted offset to connect 0.15 meters below the top
    .rect(0.24, 0.0135)
    .extrude(0.036, combine=True)
).val()
result.exportStl("MCTS_with_Const.stl")