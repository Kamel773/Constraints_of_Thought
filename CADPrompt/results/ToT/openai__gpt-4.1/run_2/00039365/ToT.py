import cadquery as cq

# Parallelogram points
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]
height = 0.425326

# Build base parallelogram and extrude
result = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
    .extrude(height)
)

# Compute bounding box to center the hole
bbox = result.val().BoundingBox()
par_min_x, par_max_x = bbox.xmin, bbox.xmax
par_min_y, par_max_y = bbox.ymin, bbox.ymax

par_center_x = (par_min_x + par_max_x) / 2
par_center_y = (par_min_y + par_max_y) / 2

# Square hole dimensions
sq_w = 0.306589
sq_h = 0.25874

# Center the square hole
hole_center_x = par_center_x
hole_center_y = par_center_y

# Subtract square hole
result = (
    result.faces('>Z').workplane(centerOption='CenterOfMass')
    .center(hole_center_x - (par_max_x + par_min_x)/2, hole_center_y - (par_max_y + par_min_y)/2)
    .rect(sq_w, sq_h, centered=True)
    .cutBlind(-height)
)

# Export
result.val().exportStl("ToT.stl")