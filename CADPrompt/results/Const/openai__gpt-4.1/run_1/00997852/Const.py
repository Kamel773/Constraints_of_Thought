import cadquery as cq

# Step 1: Create the base rectangular prism
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

base = (
    cq.Workplane("XY")
    .rect(base_length, base_width, centered=True)
    .extrude(base_height)
)

# Step 2: On top of the base, sketch a smaller rectangle centered on the base's top face
small_length = 1.43878
small_width = 0.841837
small_extrude = 0.229592

top_face_center = base.faces("+Z")

top_tier = (
    top_face_center
    .workplane(centerOption="CenterOfBoundBox")
    .rect(small_length, small_width, centered=True)
    .extrude(small_extrude)
)

# Combine base and top tier
result = base.union(top_tier)

# Export as STL
result.val().exportStl("Const.stl")