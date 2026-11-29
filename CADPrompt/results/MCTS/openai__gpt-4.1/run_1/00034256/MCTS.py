import cadquery as cq

# Dimensions
base_length = 0.75        # Length of the U base (X direction)
base_width = 0.3          # Width of the U (Y direction)
base_thickness = 0.15     # Height of the base (Z direction)
wall_thickness = 0.15     # Thickness of the U arms (Y direction)
wall_height = 0.45        # Height of the bracket arms (Z direction)
closure_extra_width = 0.45 # Amount by which closure rectangle is wider than U
closure_width = base_width + closure_extra_width
closure_thickness = wall_thickness
closure_height = wall_height

# Start with the base U-shape
# The correct order is to make a solid by extruding, then cut the middle.
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_thickness)
    .faces('>Z').workplane()
    .rect(base_length - 2*wall_thickness, base_width - wall_thickness)
    .cutBlind(-base_thickness)
)

# Build the bracket arms by extruding the side 'legs' of the U shape
# Left arm
left_arm = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .transformed(offset=(
        -0.5*(base_length - wall_thickness),
        0,
        0))
    .rect(wall_thickness, base_width)
    .extrude(wall_height - base_thickness)
)
# Right arm
right_arm = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .transformed(offset=(
        0.5*(base_length - wall_thickness),
        0,
        0))
    .rect(wall_thickness, base_width)
    .extrude(wall_height - base_thickness)
)

# Add the arms to the base
result = result.union(left_arm).union(right_arm)

# Closure element: rectangle across the open end
# Position closure so its center aligns with the open end of the U
closure_x = 0  # Centered on X
closure_y = 0.5*base_width + 0.5*closure_thickness  # Just outside the open end of the U
closure_z = base_thickness  # Sits atop the base

closure = (
    cq.Workplane("XY")
    .workplane(offset=base_thickness)
    .center(closure_x, closure_y)
    .rect(base_length, closure_thickness)
    .extrude(closure_height - base_thickness)
)

# Make the closure wider as required
if closure_width > base_width:
    closure_extension = (
        cq.Workplane("XY")
        .workplane(offset=base_thickness)
        .center(closure_x, closure_y)
        .rect(base_length, closure_width - base_width)
        .extrude(closure_height - base_thickness)
    )
    closure = closure.union(closure_extension)

# Combine all parts
result = result.union(closure)

# Export the result
result.val().exportStl("MCTS.stl")