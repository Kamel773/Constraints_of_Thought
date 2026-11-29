import cadquery as cq

# Parameters
dim_length = 0.058594  # X direction (length)
dim_width = 0.75      # Y direction (width)
dim_height = 0.216797 # Z direction (height)
fillet_radius = dim_height - 0.1875

# 1. Sketch rectangle on XY plane (centered at origin)
sketch = (
    cq.Workplane("XY")
    .rect(dim_length, dim_width)
)

# 2. Extrude to the required height
solid = sketch.extrude(dim_height)

# 3. Select the two vertices at top edge (Y=+width/2) at both ends (X=±length/2)
# CadQuery selector syntax uses '=' (single equal), not '=='
# Logical operators are lowercase: 'and', 'or'
selector = f"(Y={dim_width/2} and (X={dim_length/2} or X={-dim_length/2}))"
vertices_to_fillet = solid.vertices(selector)

# 4. Apply the fillet
result = vertices_to_fillet.fillet(fillet_radius)

# 5. Export as STL
result.val().exportStl("MCTS.stl")