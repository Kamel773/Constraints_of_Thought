import cadquery as cq

# Dimensions
total_length = 0.345      # Rectangle length
width = 0.0024            # Rectangle width
extrude_thickness = 0.002 # Thin extrusion for the base

rod_width = 0.00375       # Small rod width
rod_length = 0.0075       # Small rod thickness (along rectangle width)
rod_height = 0.75         # Small rod height (3x length as per description)

# Create base rectangle
base = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(extrude_thickness)
)

# Place the rod at one corner (let's use the lower left corner as reference)
rod = (
    cq.Workplane("XY")
    .transformed(offset=(
        -total_length/2 + rod_width/2,   # X: move to edge plus half rod width
        -width/2 + rod_length/2,         # Y: move to edge plus half rod length
        extrude_thickness                # Z: on top of base
    ))
    .box(rod_width, rod_length, rod_height)
)

# Combine base and rod
result = base.union(rod)

# Export to STL
result.val().exportStl("ToT.stl")