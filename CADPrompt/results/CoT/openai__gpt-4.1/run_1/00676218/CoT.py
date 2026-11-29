import cadquery as cq

# Dimensions
base_size = 1.5  # units
margin = 0.05625  # units (on each side)
top_size = base_size - 2 * margin  # 1.3875 units
extrude_height = 0.023438  # units

# Create the base square and extrude
base = (
    cq.Workplane('XY')
    .rect(base_size, base_size)
    .extrude(extrude_height)
)

# Create the top (smaller) square and extrude, then translate it to sit on top of the base

top = (
    cq.Workplane('XY')
    .rect(top_size, top_size)
    .extrude(extrude_height)
    .translate((0, 0, extrude_height))
)

# Combine the two solids
result = base.union(top)

# Export as STL
result.val().exportStl("CoT.stl")
