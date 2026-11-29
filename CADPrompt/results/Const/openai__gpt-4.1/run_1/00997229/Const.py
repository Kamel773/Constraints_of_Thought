import cadquery as cq

# Parameters
length = 0.848067  # length of handle
width = 0.197368   # width of handle
thickness = 0.03   # arbitrary thickness for wrench (can be adjusted)
circle1_diam = 0.157782  # left end (smaller) circle diameter
circle2_diam = 0.196626  # right end (larger) circle diameter
hole_diam = 0.094737     # diameter of both holes

# Calculate centers
handle_left_x = -length/2
handle_right_x = length/2
handle_y = 0

# Start the 2D profile
profile = (
    cq.Workplane("XY")
    # Rectangle (handle)
    .rect(length, width)
    # Left end circle
    .center(handle_left_x, handle_y)
    .circle(circle1_diam/2)
    # Right end circle
    .center(length, 0)
    .circle(circle2_diam/2)
)

# Union not needed; use .consolidateWires() to join wires if needed, but use .extrude() directly
wrench_2d = profile

# Extrude to thickness
wrench_3d = wrench_2d.extrude(thickness)

# Create holes at centers of circles
wrench_3d = (
    wrench_3d
    # Left hole
    .faces('>Z').workplane(centerOption="CenterOfMass").center(handle_left_x, handle_y)
    .hole(hole_diam, thickness)
    # Right hole
    .faces('>Z').workplane(centerOption="CenterOfMass").center(handle_right_x, handle_y)
    .hole(hole_diam, thickness)
)

# Export STL
wrench_3d.val().exportStl("Const.stl")