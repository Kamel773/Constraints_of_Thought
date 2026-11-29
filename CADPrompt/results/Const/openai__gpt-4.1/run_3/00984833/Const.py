import cadquery as cq

# Dimensions
base_length = 0.475652
base_width = 0.049547
base_height = 0.317101

top_length = 0.475652
top_width = 0.198188
top_height = 0.317101

# Step 1: Create the base rectangular prism (lower tier)
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 2 & 3: Create the upper rectangular prism (upper tier) centered above the base
# Step 4: Position the upper rectangle directly on top of the base rectangle
# It should be centered in X and Y, and its bottom at z = base_height

top = (
    cq.Workplane("XY")
    .rect(top_length, top_width)
    .extrude(top_height)
    .translate((0, 0, base_height))
)

# Combine both tiers into a single object
result = base.union(top)

# Export the result as STL
result.val().exportStl("Const.stl")