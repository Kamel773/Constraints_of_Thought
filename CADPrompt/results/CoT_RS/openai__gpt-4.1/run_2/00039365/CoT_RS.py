import cadquery as cq

# Parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]

# Extrude height
extrude_height = 0.425326

# Create the base parallelogram and extrude
parallelogram = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
    .extrude(extrude_height)
)

# Square dimensions
square_w = 0.306589
square_h = 0.25874

# Compute center of parallelogram by averaging its vertices
center_x = sum([pt[0] for pt in parallelogram_pts]) / 4.0
center_y = sum([pt[1] for pt in parallelogram_pts]) / 4.0

# Center of square relative to parallelogram
square_center = (center_x, center_y)

# Cut the square hole through the parallelogram
result = (
    parallelogram
    .faces('>Z') # Select top face
    .workplane(centerOption='CenterOfMass')
    .center(square_center[0] - (sum([parallelogram_pts[0][0], parallelogram_pts[3][0]]) / 2.0),
            square_center[1] - (sum([parallelogram_pts[0][1], parallelogram_pts[1][1]]) / 2.0))
    .rect(square_w, square_h, forConstruction=False)
    .cutBlind(-extrude_height)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")
