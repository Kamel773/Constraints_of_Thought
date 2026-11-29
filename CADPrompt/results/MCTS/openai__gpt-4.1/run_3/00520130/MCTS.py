import cadquery as cq

# Main rectangle
length = 1.05
width = 0.375
height = 0.9

# Groove rectangle dimensions
groove_length = 0.6
groove_width = 0.15

doc = cq.Workplane("XY")
# Step 1 & 2: Main rectangle prism
main = doc.rect(length, width).extrude(height)

# Step 3: Left groove rectangle
# The left face is at X = -length/2
# Center the groove vertically (Y) and in Z
left_face_center = (-length/2, 0, height/2)
left_groove = (
    cq.Workplane("YZ")
    .transformed(offset=left_face_center)
    .rect(groove_width, groove_length)
    .extrude(-height)
)

# Step 4: Right groove rectangle
# The right face is at X = +length/2
right_face_center = (length/2, 0, height/2)
right_groove = (
    cq.Workplane("YZ")
    .transformed(offset=right_face_center)
    .rect(groove_width, groove_length)
    .extrude(height)
)

# Combine all features
grooved_rect = main.union(left_groove).union(right_groove)

# Export to STL
grooved_rect.val().exportStl("MCTS.stl")