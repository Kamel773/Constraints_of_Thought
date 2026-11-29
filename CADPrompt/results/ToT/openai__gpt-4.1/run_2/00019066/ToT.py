import cadquery as cq

# Dimensions
length = 0.345         # main rectangle length
width = 0.0024         # main rectangle width
thickness = 0.002      # main rectangle extrusion (marginal)

rod_width = 0.00375    # rod cross-section width
rod_depth = 0.0075     # rod cross-section depth
rod_height = 0.75      # rod extrusion height (3 * length)

# Base rectangle
base = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(thickness)
)

# Place the rod at one corner (let's use the lower-left corner)
rod = (
    cq.Workplane('XY')
    .workplane(offset=thickness)
    .transformed(offset=(length/2 - rod_width/2, width/2 - rod_depth/2, 0))
    .rect(rod_width, rod_depth)
    .extrude(rod_height)
)

# Combine
assembly = base.union(rod)

# Export
assembly.val().exportStl("ToT.stl")