import cadquery as cq

# Base square dimensions
base_size = 1.5
base_height = 0.023438

# Margin for the top square
margin = 0.05625
# Top square dimensions
smaller_size = base_size - 2 * margin

top = (
    cq.Workplane("XY")
    .rect(smaller_size, smaller_size)
    .extrude(base_height)
)

base = (
    cq.Workplane("XY")
    .rect(base_size, base_size)
    .extrude(base_height)
)

# Move the top square up so it sits on the base
result = base.union(top.translate((0, 0, base_height)))

# Export to STL
result.val().exportStl("CoT_RS.stl")