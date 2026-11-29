import cadquery as cq

# Step 1: Create the base rectangle
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Step 2: Create the upper (smaller) rectangle
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592

# The smaller rectangle is centered on top of the base
# Calculate the Z position so it sits on top of the base
z_top_of_base = base_height / 2

upper = (
    cq.Workplane("XY")
    .workplane(offset=z_top_of_base)
    .rect(upper_length, upper_width)
    .extrude(upper_height)
)

# Step 3: Combine both tiers
result = base.union(upper)

# Step 4: Export to STL
result.val().exportStl("CoT_RS.stl")