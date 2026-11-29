import cadquery as cq

# Parameters
total_length = 0.75      # Length of the base (X direction)
inner_width = 0.3        # Inner width of U (Y direction)
wall_thickness = 0.1     # Thickness of U arms
base_height = 0.15       # Height of the base
arm_height = 0.45        # Height of U arms above base
closure_extra = 0.45     # Amount wider than U's width for closure
closure_height = arm_height - base_height  # Height of closure part

# Calculate positions
y0 = -inner_width/2 - wall_thickness  # Bottom of outer U
# 1. Create the base (full rectangle)
base = (
    cq.Workplane("XY")
    .rect(total_length, inner_width + 2*wall_thickness)
    .extrude(base_height)
)

# 2. Create the two side arms as vertical blocks
side_arm = (
    cq.Workplane("XY")
    .rect(wall_thickness, arm_height)
    .extrude(wall_thickness)
)
# Left arm
left_arm = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .transformed(offset=( -total_length/2 + wall_thickness/2, 0, 0), rotate=(90,0,0))
    .rect(wall_thickness, arm_height)
    .extrude(inner_width + 2*wall_thickness)
)
# Right arm
right_arm = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .transformed(offset=( total_length/2 - wall_thickness/2, 0, 0), rotate=(90,0,0))
    .rect(wall_thickness, arm_height)
    .extrude(inner_width + 2*wall_thickness)
)

# 3. Create closure rectangle at the open end, wider than U by closure_extra
closure_width = inner_width + 2*wall_thickness + closure_extra
closure_length = wall_thickness   # Thickness of closure
closure = (
    cq.Workplane("XY")
    .workplane(offset=base_height)
    .transformed(offset=(0, total_length/2 - closure_length/2, 0))
    .rect(closure_width, closure_length)
    .extrude(closure_height)
)

# 4. Combine all parts
bracket = base.union(left_arm).union(right_arm).union(closure)

# Export
bracket.val().exportStl("CoT.stl")