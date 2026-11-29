import cadquery as cq

# Dimensions
length = 0.475652
base_width = 0.049547
upper_width = 0.198188
height = 0.317101

# Step 1 & 2: Create and extrude the base rectangle (lower tier)
lower_tier = (
    cq.Workplane("XY")
    .rect(length, base_width)
    .extrude(height)
)

# Step 3: Create the upper rectangle sketch for the second tier, centered
# Step 4: Extrude the upper rectangle upward from the top face of the lower tier
upper_tier = (
    lower_tier
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(length, upper_width)
    .extrude(height)
)

# Export the final solid
upper_tier.val().exportStl("Const.stl")