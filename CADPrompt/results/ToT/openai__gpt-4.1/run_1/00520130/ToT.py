import cadquery as cq

# Base rectangle parameters
base_length = 1.05
base_width = 0.375
base_height = 0.9

# Groove (side rectangle) parameters
side_length = 0.6
side_width = 0.15
side_height = base_height

# Start a workplane for the base rectangle
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Calculate positions for side rectangles (left and right sides)
# The side rectangles are attached along the midpoints of the left and right faces
x_offset = (base_length / 2) + (side_length / 2)
y_offset = 0  # Centered along Y-axis
z_offset = 0  # Start at bottom face

# Left side groove
left_groove = (
    cq.Workplane("XY")
    .center(-x_offset, 0)
    .rect(side_length, side_width)
    .extrude(-side_height)  # Extrude outward (opposite base direction)
)

# Right side groove
right_groove = (
    cq.Workplane("XY")
    .center(x_offset, 0)
    .rect(side_length, side_width)
    .extrude(-side_height)
)

# Combine all parts
grooved_rectangle = base.union(left_groove).union(right_groove)

grooved_rectangle.val().exportStl("ToT.stl")