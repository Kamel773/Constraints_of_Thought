import cadquery as cq

# Step 1: Define parameters for the rectangular block
length = 0.75         # X dimension
width = 0.1875        # Y dimension
height = 0.00391      # Z dimension
hole_diameter = 0.12512

# Step 2: Create the base rectangular block
block = cq.Workplane("XY").box(length, width, height)

# Step 3: Locate the center of the top face and create the hole
# The center is at (0, 0) in the XY plane
hole = (
    block
    .faces(">Z")               # Select the top face
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter, depth=height)  # Step 4: Cut hole through the full height
)

# Export as STL
hole.val().exportStl("Const.stl")