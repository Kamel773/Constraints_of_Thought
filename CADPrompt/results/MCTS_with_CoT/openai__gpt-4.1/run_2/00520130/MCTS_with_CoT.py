import cadquery as cq
# Create main rectangle in XY plane
main_body = cq.Workplane("XY").rect(1.05, 0.375).extrude(0.9)
# Create left groove rectangle on the left (negative X) face
left_face_center = (-1.05/2, 0, 0.9/2)
left_groove = (
    cq.Workplane("XY")
    .center(left_face_center[0] - 0.001, left_face_center[1])
    .workplane(offset=left_face_center[2])
    .rect(0.6, 0.15)
    .extrude(-0.9)
)
# Create right groove rectangle on the right (positive X) face
right_face_center = (1.05/2, 0, 0.9/2)
right_groove = (
    cq.Workplane("XY")
    .center(right_face_center[0] + 0.001, right_face_center[1])
    .workplane(offset=right_face_center[2])
    .rect(0.6, 0.15)
    .extrude(0.9)
)
# Combine all features
result = main_body.union(left_groove).union(right_groove)
result.val().exportStl("MCTS_with_CoT.stl")