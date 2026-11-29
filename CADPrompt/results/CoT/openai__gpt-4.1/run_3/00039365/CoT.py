import cadquery as cq

# Parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]

# Extrude parallelogram sketch
parallelogram = (
    cq.Workplane('XY')
    .polyline(parallelogram_pts)
    .close()
    .extrude(0.425326)
)

# Parallelogram bounding box for centering
min_x = min([pt[0] for pt in parallelogram_pts])
max_x = max([pt[0] for pt in parallelogram_pts])
min_y = min([pt[1] for pt in parallelogram_pts])
max_y = max([pt[1] for pt in parallelogram_pts])
center_x = (min_x + max_x) / 2
center_y = (min_y + max_y) / 2

# Square dimensions
sq_w = 0.306589
sq_h = 0.25874

# Calculate lower left corner of the square for centering
sq_lowerleft_x = center_x - sq_w/2
sq_lowerleft_y = center_y - sq_h/2

# Cut square hole through the entire height
result = (
    parallelogram
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(center_x, center_y)
    .rect(sq_w, sq_h, centered=True)
    .cutBlind(-0.425326)
)

# Export to STL
result.val().exportStl("CoT.stl")
