import cadquery as cq

# Parameters
dx = 0.66788  # length (X direction)
dy = 0.75     # width (Y direction)
dz = 0.32847  # height (extrusion along Z)

# Create the centered extruded rectangle
result = (
    cq.Workplane("XY")
    .rect(dx, dy, centered=True)
    .extrude(dz, both=False)
)

# Ensure the solid is centered in all axes (it is by construction)
# Export to STL
result.val().exportStl("MCTS.stl")