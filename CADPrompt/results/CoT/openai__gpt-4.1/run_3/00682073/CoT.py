import cadquery as cq

# Step 1: Create the main rectangular block
length = 0.75  # X
width = 0.5    # Y
height = 0.75  # Z
result = cq.Workplane("XY").box(length, width, height)

# Step 2: Create the cutout for the 'U' shape
cutout_length = 0.25  # X (left-to-right)
cutout_height = 0.5   # Y (front-to-back)
cutout_depth = 0.25   # Z (downwards)

# The cutout is positioned centered on X and Y, and aligned with the top face (max Z)
# So we move to the top face, then to the center of the face for the rectangle
result = (
    result.faces("+Z")
          .workplane(centerOption="CenterOfBoundBox")
          .center(0, 0)  # Centered in X and Y
          .rect(cutout_length, cutout_height, forConstruction=False)
          .cutBlind(-cutout_depth)
)

# Export the result as STL
result.val().exportStl("CoT.stl")