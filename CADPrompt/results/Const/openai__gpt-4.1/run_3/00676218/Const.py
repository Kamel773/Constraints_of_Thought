import cadquery as cq

# Parameters
base_width = 1.5
base_length = 1.5
base_height = 0.023438
margin = 0.05625

top_width = base_width - 2 * margin
top_length = base_length - 2 * margin
top_height = base_height

# Step 1: Create the base square sketch
base = (
    cq.Workplane("XY")
    .rect(base_width, base_length)
    .extrude(base_height)
)

# Step 3: Create the smaller square for the upper plate
# It is centered by default in CadQuery if we use the same origin
smaller = (
    cq.Workplane("XY")
    .rect(top_width, top_length)
    .extrude(top_height)
)

# Step 4: Move the smaller extruded square so its bottom aligns with the top of the base
smaller = smaller.translate((0, 0, base_height))

# Combine the two solids
result = base.union(smaller)

# Export the result
result.val().exportStl("Const.stl")