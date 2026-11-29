import cadquery as cq

# Dimensions
base_length = 0.75     # Length of the U base
u_width = 0.3          # Width between the U legs
wall_thickness = 0.1   # Wall thickness of the U shape
base_height = 0.15     # Height of the U base
leg_height = 0.45      # Height of the U legs above the base
cap_extra_width = 0.45 # Width added to the cap (over U width)

# Derived dimensions
outer_width = u_width + 2*wall_thickness
cap_width = u_width + cap_extra_width
cap_thickness = wall_thickness

# Create the base (rectangle)
base = (
    cq.Workplane("XY")
    .rect(base_length, outer_width)
    .extrude(base_height)
)

# Create the two vertical legs (uprights)
leg_left = (
    cq.Workplane("XY")
    .transformed(offset=(
        -0.5*base_length + 0.5*wall_thickness,
        0,
        base_height
    ))
    .rect(wall_thickness, outer_width)
    .extrude(leg_height)
)

leg_right = (
    cq.Workplane("XY")
    .transformed(offset=(
        0.5*base_length - 0.5*wall_thickness,
        0,
        base_height
    ))
    .rect(wall_thickness, outer_width)
    .extrude(leg_height)
)

# Create the closing rectangle (cap) at the top, wider than the U
cap = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, base_height + leg_height - cap_thickness/2))
    .rect(cap_width, cap_thickness)
    .extrude(cap_thickness)
)

# Combine all parts
bracket = base.union(leg_left).union(leg_right).union(cap)

# Export to STL
bracket.val().exportStl("CoT.stl")