import cadquery as cq

# Dimensions
base_length = 1.5  # Base square side length
base_height = 0.023438  # Extrusion height for both layers
margin = 0.05625  # Margin to reduce on each side for the top square

top_length = base_length - 2 * margin  # Top square side length

# Step 1 & 2: Create and extrude base square
base = (
    cq.Workplane("XY")
    .rect(base_length, base_length)
    .extrude(base_height)
)

# Step 3 & 4: Create and center the smaller top square
# Step 5: Extrude the top square
# Step 6: Stack the top square on the base

top = (
    cq.Workplane("XY")
    .rect(top_length, top_length)
    .extrude(base_height)
    .translate((0, 0, base_height))  # Move the top layer above the base
)

# Combine the two solids
result = base.union(top)

# Export the result
result.val().exportStl("Const.stl")