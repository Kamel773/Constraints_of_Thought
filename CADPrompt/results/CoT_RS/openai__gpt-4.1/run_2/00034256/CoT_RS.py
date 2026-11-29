import cadquery as cq

# Parameters
base_length = 0.75     # length of the U base
u_width = 0.3          # inner width between U legs
wall_thickness = 0.1   # wall thickness of U legs
leg_height = 0.45      # height of U legs (vertical part)
base_thickness = 0.15  # thickness of the base
cap_extra = 0.45       # how much wider the cap is than the U
cap_thickness = 0.1    # thickness of the cap closing the U

# Derived
outer_width = u_width + 2 * wall_thickness
cap_width = u_width + cap_extra

# Create the base
base = (
    cq.Workplane("XY")
    .box(base_length, outer_width, base_thickness, centered=(True, True, False))
)

# Create the two U-legs
leg1 = (
    cq.Workplane("XY")
    .transformed(offset=(
        -0.5 * (base_length - wall_thickness),
        0.5 * (u_width + wall_thickness),
        base_thickness
    ))
    .box(
        wall_thickness,
        wall_thickness,
        leg_height,
        centered=(True, True, False)
    )
)
leg2 = (
    cq.Workplane("XY")
    .transformed(offset=(
        0.5 * (base_length - wall_thickness),
        0.5 * (u_width + wall_thickness),
        base_thickness
    ))
    .box(
        wall_thickness,
        wall_thickness,
        leg_height,
        centered=(True, True, False)
    )
)

# Cap (closing the open part of the U)
cap = (
    cq.Workplane("XY")
    .transformed(offset=(
        0,
        0.5 * (outer_width + cap_width) / 2,
        base_thickness + leg_height - cap_thickness
    ))
    .box(
        base_length,
        cap_width,
        cap_thickness,
        centered=(True, True, False)
    )
)

# Combine all parts
u_bracket = base.union(leg1).union(leg2).union(cap)

# Export
u_bracket.val().exportStl("CoT_RS.stl")