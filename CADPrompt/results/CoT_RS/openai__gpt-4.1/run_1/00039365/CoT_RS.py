import cadquery as cq

# Parallelogram points
d1 = [(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438)]
height = 0.425326

# Create a workplane and sketch the parallelogram
parallelogram = (
    cq.Workplane("XY")
    .polyline(d1 + [d1[0]])  # Close the profile
    .close()
    .extrude(height)
)

# Square (rectangle) dimensions
square_w = 0.306589
square_h = 0.25874

# Parallelogram bounds for central placement
par_min_x = min(x for x, y in d1)
par_max_x = max(x for x, y in d1)
par_min_y = min(y for x, y in d1)
par_max_y = max(y for x, y in d1)
par_center_x = (par_min_x + par_max_x) / 2
par_center_y = (par_min_y + par_max_y) / 2

# Subtract the centrally-placed rectangular hole
result = (
    parallelogram.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(par_center_x, par_center_y)
    .rect(square_w, square_h, forConstruction=False)
    .cutBlind(-height)
)

# Export
result.val().exportStl("CoT_RS.stl")