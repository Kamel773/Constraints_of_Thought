import cadquery as cq

# Step 1: Define the outer dimensions
outer_width = 0.06      # meters
outer_length = 0.06     # meters
height = 0.75           # meters
padding = 0.0045        # meters (wall thickness)

# Step 2: Create the outer box (pipe outer boundary)
outer_box = (
    cq.Workplane("XY")
    .box(outer_width, outer_length, height, centered=(True, True, False))
)

# Step 3: Compute the inner dimensions
inner_width = outer_width - 2 * padding
inner_length = outer_length - 2 * padding

# Step 4: Create the inner box (hollow region), positioned concentrically
# The inner box is created at the same XY center, but needs to be aligned at the same base (Z=0)
inner_box = (
    cq.Workplane("XY")
    .box(inner_width, inner_length, height, centered=(True, True, False))
)

# Step 5: Subtract inner box from outer box to get the pipe
pipe = outer_box.cut(inner_box)

# Export the result
pipe.val().exportStl("Const.stl")