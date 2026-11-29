import cadquery as cq

# Dimensions
length = 1.125        # X direction
width = 1.5           # Y direction
height = 0.039474     # Z direction
hole_diam = 0.059211
inset_x = 0.108553    # from left edge (X)
inset_y = 0.098684    # from top/bottom edge (Y)

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width, centered=False)
    .extrude(height)
)

# Calculate hole centers (on left side, inset from edges)
hole_centers = [
    (inset_x, inset_y),                         # Top-left hole
    (inset_x, width - inset_y)                  # Bottom-left hole
]

# Add two holes (remove centerOption, default is fine for our case)
result = (
    result.faces('>Z')
    .workplane(origin=(0, 0, height))
    .pushPoints(hole_centers)
    .hole(hole_diam)
)

# Export STL
result.val().exportStl("MCTS.stl")