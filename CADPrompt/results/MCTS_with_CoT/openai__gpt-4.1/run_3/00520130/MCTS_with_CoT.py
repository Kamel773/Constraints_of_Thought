import cadquery as cq
# Step 1: Create the base rectangle in the X-Y plane
base = cq.Workplane("XY").rect(1.05, 0.375).extrude(0.9)
# Step 2: Create and extrude the left-side rectangle (groove)
left_face_center = (-1.05/2, 0, 0.9/2)
left_sketch = (
    cq.Workplane("YZ")
    .center(0, 0)
    .rect(0.9, 0.15)
    .extrude(-0.6)
    .translate((left_face_center[0], left_face_center[1], left_face_center[2]))
)
# Step 3: Create and extrude the right-side rectangle (groove)
right_face_center = (1.05/2, 0, 0.9/2)
right_sketch = (
    cq.Workplane("YZ")
    .center(0, 0)
    .rect(0.9, 0.15)
    .extrude(0.6)
    .translate((right_face_center[0], right_face_center[1], right_face_center[2]))
)
# Step 4: Combine all parts
result = base.union(left_sketch).union(right_sketch)
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")