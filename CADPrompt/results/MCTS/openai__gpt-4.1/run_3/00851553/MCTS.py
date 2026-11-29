import cadquery as cq

# Parameters
workbench_length = 1.05974
workbench_width = 0.362338
workbench_thickness = workbench_width  # 0.362338
hollow_length = 0.954546
hollow_width = 0.261039
hollow_depth = 0.314632
leg_length = 0.041039
leg_width = 0.136796
leg_height = hollow_depth  # 0.314632
rod_diameter = 0.108522

# 1. Create the workbench top (outer rectangle)
workbench = (
    cq.Workplane("XY")
    .rect(workbench_length, workbench_width)
    .extrude(workbench_thickness)
)

# 2. Hollow out the center (inner rectangle cut)
workbench = (
    workbench.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(hollow_length, hollow_width)
    .cutBlind(-hollow_depth)
)

# 3. Add left and right legs
leg_y = (workbench_width - leg_width) / 2
leg_z = hollow_depth / 2  # Half of leg height below the bottom face
leg_x_offset = (workbench_length / 2) - (leg_length / 2)

# Left leg (at -X)
left_leg = (
    cq.Workplane("XY")
    .transformed(offset=( -leg_x_offset, 0, -leg_height/2 ))
    .rect(leg_length, leg_width)
    .extrude(leg_height)
)

# Right leg (at +X)
right_leg = (
    cq.Workplane("XY")
    .transformed(offset=( leg_x_offset, 0, -leg_height/2 ))
    .rect(leg_length, leg_width)
    .extrude(leg_height)
)

# Combine workbench and legs
assembly = workbench.union(left_leg).union(right_leg)

# 4. Rod connecting legs near their bottom ends
# Rod endpoints: aligned with leg centers, near the bottom of the legs
rod_y = 0  # Centered in Y
rod_z = -leg_height + rod_diameter/2  # Position near the bottom of the legs
rod_length = workbench_length - leg_length  # Distance between legs
rod_center_x = 0  # Centered between legs

# The error was due to 'centered' and 'both' being passed to extrude,
# which are not valid for cadquery's extrude(). Instead, we use 'workplane(...).transformed' for correct placement.
rod = (
    cq.Workplane("XY")
    .transformed(offset=(rod_center_x, rod_y, rod_z))
    .circle(rod_diameter/2)
    .extrude(rod_length)
    .translate((0,0,-rod_length/2))
)

# Add rod to the assembly
final_model = assembly.union(rod)

# Export as STL
final_model.val().exportStl("MCTS.stl")