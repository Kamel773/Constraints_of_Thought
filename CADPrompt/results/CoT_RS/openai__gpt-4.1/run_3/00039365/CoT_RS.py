import cadquery as cq

# 1. Define the parallelogram as a wire (polygon)
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]

# Create the base parallelogram sketch
parallelogram_wire = cq.Workplane("XY").polyline(parallelogram_pts).close()

# 2. Extrude the parallelogram to the specified height
height = 0.425326
parallelogram_solid = parallelogram_wire.extrude(height)

# 3. Calculate the center of the parallelogram for square placement
# We'll use the average of the 4 points to find the centroid
x_center = sum([p[0] for p in parallelogram_pts]) / 4
y_center = sum([p[1] for p in parallelogram_pts]) / 4

# 4. Draw the square centered in the parallelogram
square_width = 0.306589
square_height = 0.25874

# The square's lower left corner position
square_origin_x = x_center - square_width/2
square_origin_y = y_center - square_height/2

# 5. Create the cutout (square hole)
square_hole = (
    cq.Workplane("XY")
    .center(x_center, y_center)
    .rect(square_width, square_height)
    .extrude(height + 0.01) # Add small tolerance to ensure through cut
)

# 6. Subtract the square hole from the parallelogram solid
final_solid = parallelogram_solid.cut(square_hole)

# 7. Export to STL
final_solid.val().exportStl("CoT_RS.stl")