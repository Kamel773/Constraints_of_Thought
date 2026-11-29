import cadquery as cq

# Base square dimensions
base_length = 1.5
base_height = 0.023438

# Margin for the top square on each side
top_margin = 0.05625
# Top square dimensions
top_length = base_length - 2 * top_margin
top_height = base_height

# Create the base square and extrude
base = (
    cq.Workplane('XY')
    .rect(base_length, base_length)
    .extrude(base_height)
)

# Create the top, slightly smaller square, extruded to the same height
# Place it on top of the base
stacked = (
    base
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .rect(top_length, top_length)
    .extrude(top_height)
)

# Export to STL
stacked.val().exportStl("CoT.stl")