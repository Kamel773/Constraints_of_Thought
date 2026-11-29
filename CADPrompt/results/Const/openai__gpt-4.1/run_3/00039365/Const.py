import cadquery as cq

# Step 1: Sketch the parallelogram profile in the XY plane
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]

parallelogram_wk = (
    cq.Workplane("XY")
    .polyline(parallelogram_pts)
    .close()
)

# Step 2: Extrude the parallelogram profile to the specified height
parallelogram_height = 0.425326
solid = parallelogram_wk.extrude(parallelogram_height)

# Step 3: Define the square (rectangle) cutting profile
square_width = 0.306589
square_height = 0.25874

# Step 4: Center the square in the top face of the parallelogram
# Get the center of the top face
faces = solid.faces("+Z")
top_face_center = faces.val().Center()

# Calculate the position to place the square such that it is centered on the top face
# The Workplane.origin is at (0,0), so use the center coordinates
square_center_x = top_face_center.x
square_center_y = top_face_center.y

# Step 5: Cut the square downward through the entire solid
result = (
    solid.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .center(0, 0)
    .rect(square_width, square_height, centered=True)
    .cutBlind(-parallelogram_height)
)

# Export the result as STL
result.val().exportStl("Const.stl")