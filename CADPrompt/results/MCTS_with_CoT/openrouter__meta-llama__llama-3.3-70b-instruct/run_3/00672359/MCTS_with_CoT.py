import cadquery as cq
result = (
    cq.Workplane("XY")
    .rect(0.32592, 0.32592)
    .extrude(0.023387)
    .faces("<Z")
    .workplane()
    .moveTo(0, 0.32592)
    .lineTo(0.32592, 0.32592)
    .lineTo(0.32592, 0)
    .close()
    .extrude(0.023387)
)
try:
    result = result.fillet(0.001)
except Exception as e:
    print(f"Error: {str(e)}")
result.val().exportStl("MCTS_with_CoT.stl")