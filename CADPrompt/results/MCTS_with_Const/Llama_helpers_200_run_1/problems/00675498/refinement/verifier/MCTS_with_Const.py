import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(0.75, 0.664347)
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .moveTo(0, 0.664347/2)
    .lineTo(0.562673, 0.664347/2)
    .lineTo(0.280836, 0.664347/2 + 0.374227)
    .lineTo(0, 0.664347/2 + 0.374227)
    .close()
    .extrude(0.664347)
).val()
result.exportStl("MCTS_with_Const.stl")