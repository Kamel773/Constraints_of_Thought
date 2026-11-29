import cadquery as cq

# Define the parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]

# Create the 2D parallelogram wire
parallelogram_wire = cq.Workplane("XY").polyline(parallelogram_pts).close()

# Extrude the parallelogram
parallelogram_solid = parallelogram_wire.extrude(0.425326)

# Calculate parallelogram's center (average of the vertices)
px = [pt[0] for pt in parallelogram_pts]
py = [pt[1] for pt in parallelogram_pts]
center_x = sum(px) / 4
center_y = sum(py) / 4

# Square dimensions
sq_w = 0.306589
sq_h = 0.25874

# Find the top face for the cut
# Use faces('+Z') since we extruded along Z+
top_face = parallelogram_solid.faces("+Z")

# Create the hole by locating to the parallelogram's center
result = (
    top_face
    .workplane(origin=(center_x, center_y, 0))
    .rect(sq_w, sq_h)
    .cutBlind(-0.425326)
)

# Save to STL
result.val().exportStl("MCTS.stl")