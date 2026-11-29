import cadquery as cq

# Step 1: Create the base rectangle in the X-Y plane
base = cq.Workplane("XY").rect(1.05, 0.375).extrude(0.9)

# Step 2: Create the left protruding rectangle
left_face_center = (-1.05/2, 0, 0.9/2)
left_protrusion = (
    cq.Workplane("XY")
    .workplane(offset=0.9/2)
    .center(-1.05/2 - 0.6/2, 0)
    .rect(0.6, 0.15)
    .extrude(-0.9)
)

# Step 3: Create the right protruding rectangle
right_face_center = (1.05/2, 0, 0.9/2)
right_protrusion = (
    cq.Workplane("XY")
    .workplane(offset=0.9/2)
    .center(1.05/2 + 0.6/2, 0)
    .rect(0.6, 0.15)
    .extrude(-0.9)
)

# Combine all parts
result = base.union(left_protrusion).union(right_protrusion)

result.val().exportStl("MCTS_with_CoT.stl")