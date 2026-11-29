import cadquery as cq

# Parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]
parallelogram_height = 0.425326

# Create the base parallelogram and extrude
result = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
    .extrude(parallelogram_height)
)

# Square hole dimensions
square_w = 0.306589
square_h = 0.25874

# Compute parallelogram center (average of vertices)
parallelogram_center_x = sum([pt[0] for pt in parallelogram_pts]) / 4
parallelogram_center_y = sum([pt[1] for pt in parallelogram_pts]) / 4

# Position square hole at center of parallelogram
square_center_x = parallelogram_center_x
square_center_y = parallelogram_center_y

# Add square cutout
result = (
    result.faces('>Z').workplane(centerOption='CenterOfMass')
    .center(square_center_x - (parallelogram_pts[0][0] + parallelogram_pts[2][0])/2, 
            square_center_y - (parallelogram_pts[0][1] + parallelogram_pts[2][1])/2)
    .rect(square_w, square_h)
    .cutBlind(-parallelogram_height)
)

# Export as STL
result.val().exportStl("ToT.stl")