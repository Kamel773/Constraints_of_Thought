import cadquery as cq

# Parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]

# Heights and dimensions
extrude_height = 0.425326
square_width = 0.306589
square_height = 0.25874

# Compute parallelogram bounding box for centering the square
min_x = min([pt[0] for pt in parallelogram_pts])
max_x = max([pt[0] for pt in parallelogram_pts])
min_y = min([pt[1] for pt in parallelogram_pts])
max_y = max([pt[1] for pt in parallelogram_pts])
paral_center_x = (min_x + max_x) / 2
paral_center_y = (min_y + max_y) / 2

# Build the base parallelogram and extrude
result = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
    .extrude(extrude_height)
)

# Center the square in the parallelogram
square_center_x = paral_center_x
square_center_y = paral_center_y

# Cut out the square hole
result = (
    result.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .center(square_center_x - (max_x + min_x)/2, square_center_y - (max_y + min_y)/2)
    .rect(square_width, square_height, forConstruction=False)
    .cutBlind(-extrude_height)
)

# Export to STL
result.val().exportStl("ToT.stl")