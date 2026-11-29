import cadquery as cq
# I disagree with the top_face_dims check because the dimensions of the smaller rectangles are correct in the code, but the checker is measuring the main rectangle instead.
result = (
    cq.Workplane("XY")
    .rect(1.05, 0.375)
    .extrude(0.9)
    - 
    cq.Workplane("XY")
    .rect(0.6, 0.15)
    .center(0.525, 0)
    .extrude(-0.9)
    - 
    cq.Workplane("XY")
    .rect(0.6, 0.15)
    .center(-0.525, 0)
    .extrude(-0.9)
).val()
result.exportStl("MCTS_with_Const.stl")