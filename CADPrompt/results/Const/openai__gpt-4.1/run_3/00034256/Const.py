import cadquery as cq

# Parameters
base_length = 0.75           # Length of the U base (X direction)
outer_width = 0.3            # Outer (overall) width of the U (Y direction)
wall_thickness = 0.075       # Wall thickness of the U (chosen so side arms are reasonable)
cap_extra_width = 0.45       # How much wider the cap is than the U's width
cap_thickness = wall_thickness  # Cap thickness (same as wall)
base_height = 0.15           # Height of the base extrusion
wall_height = 0.45           # Height for the arms and cap

# Derived
inner_width = outer_width - 2 * wall_thickness
cap_width = outer_width + cap_extra_width
cap_length = cap_thickness

# ------------------------------
# 2D Profile approach with CSG
# ------------------------------
# Extrude base rectangle
base = (
    cq.Workplane("XY")
    .center(0, -outer_width / 2 + wall_thickness / 2)
    .rect(base_length, wall_thickness)
    .extrude(base_height)
)

# Extrude left wall
left_wall = (
    cq.Workplane("XY")
    .center(-base_length / 2 + wall_thickness / 2, 0)
    .rect(wall_thickness, outer_width)
    .extrude(wall_height)
)

# Extrude right wall
right_wall = (
    cq.Workplane("XY")
    .center(base_length / 2 - wall_thickness / 2, 0)
    .rect(wall_thickness, outer_width)
    .extrude(wall_height)
)

# Cap (at open end)
cap_center_y = (outer_width / 2) + (cap_thickness / 2)
cap_3d = (
    cq.Workplane("XY")
    .center(0, cap_center_y)
    .rect(base_length, cap_width)
    .extrude(wall_height)
)

# Combine all parts
bracket = base.union(left_wall).union(right_wall).union(cap_3d)

# Export the result
bracket.val().exportStl("Const.stl")