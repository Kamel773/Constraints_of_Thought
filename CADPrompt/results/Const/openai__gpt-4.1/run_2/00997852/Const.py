import cadquery as cq

# Step 1: Create the base rectangular prism (bottom tier)
length = 1.5
width = 0.153061
height = 0.918367

base = cq.Workplane("XY").box(length, width, height)

# Step 2: Sketch a smaller rectangle on the top face, centered
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592

# Move to the top face of the base
upper_tier = (
    base
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(upper_length, upper_width, centered=True)
    .extrude(upper_height)
)

# The final object is 'upper_tier'. Export as STL.
upper_tier.val().exportStl("Const.stl")