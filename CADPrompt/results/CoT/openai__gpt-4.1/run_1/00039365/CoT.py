import cadquery as cq

# Parallelogram base points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]

# Create the parallelogram wire and face, then extrude
parallelogram = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
    .extrude(0.425326)
)

# Square dimensions
square_width = 0.306589
square_height = 0.25874

# Find parallelogram center for positioning the square
# Since the parallelogram is defined by its vertices, calculate its centroid
px = [p[0] for p in parallelogram_pts]
py = [p[1] for p in parallelogram_pts]
centroid_x = sum(px) / 4
centroid_y = sum(py) / 4

# Center the square at (centroid_x, centroid_y)
# The square will be cut through the entire height
result = (
    parallelogram
    .faces('>Z')
    .workplane(origin=(centroid_x, centroid_y, 0))
    .center(0, 0)
    .rect(square_width, square_height, forConstruction=False)
    .cutBlind(-0.425326)
)

# Export the result to STL
result.val().exportStl("CoT.stl")