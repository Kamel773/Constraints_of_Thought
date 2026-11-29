import cadquery as cq

# Parameters
base_length = 0.75  # U-shaped base length (Y direction)
base_width = 0.3    # U-shaped base width (X direction)
wall_thickness = 0.15  # U arms thickness (thickness of the U walls and closing bar)
close_extra = 0.45     # Closing rectangle is this much wider than the U
base_height = 0.15     # Height of the base and closing bar
arm_height = 0.45      # Total height to extrude arms

# Derived values
half_base_width = base_width / 2
half_close_width = (base_width + close_extra) / 2

# 1. Create the main base (rectangle)
base = cq.Workplane("XY").rect(base_width, wall_thickness).extrude(base_height)

# 2. Create the two arms as vertical prisms
left_arm = (
    cq.Workplane("XY")
    .moveTo(-half_base_width + wall_thickness/2, wall_thickness/2 + (base_length - wall_thickness)/2)
    .rect(wall_thickness, base_length - wall_thickness)
    .extrude(arm_height)
)
right_arm = (
    cq.Workplane("XY")
    .moveTo(half_base_width - wall_thickness/2, wall_thickness/2 + (base_length - wall_thickness)/2)
    .rect(wall_thickness, base_length - wall_thickness)
    .extrude(arm_height)
)

# 3. Create the closing rectangle (bar) at the top of the U
close_bar = (
    cq.Workplane("XY")
    .moveTo(0, base_length + wall_thickness/2)
    .rect(base_width + close_extra, wall_thickness)
    .extrude(base_height)
)

# 4. Combine all parts
result = base.union(left_arm).union(right_arm).union(close_bar)

result.val().exportStl("MCTS_with_Const.stl")
