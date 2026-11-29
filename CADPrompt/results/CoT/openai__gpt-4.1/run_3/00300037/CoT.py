import cadquery as cq

# Dimensions
u_length = 0.75
u_width = 0.199115
u_thickness = 0.165929

# U-shape parameters
u_wall = 0.12  # wall thickness for U arms
u_leg_length = 0.5  # how deep the U goes (arbitrary, must be < u_length)

# Squares
sq_w = 0.126106
sq_h = 0.225664
sq_z = u_thickness

# Start on the XY plane
# Step 1: Sketch the U-shape (rectangle with a rectangle cut from the bottom)
result = (
    cq.Workplane("XY")
    .rect(u_length, u_width)
    .extrude(u_thickness)
    # Cut out the bottom, leaving a U shape
    .faces("<Z").workplane()
    .rect(u_length - 2*u_wall, u_width)
    .extrude(-u_thickness)
    .faces("<Z").workplane(centerOption='CenterOfMass')
    .rect(u_length - 2*u_wall, u_width - u_leg_length)
    .extrude(-u_thickness)
)

# Step 2: Add left square at the bottom left corner, slightly overlapping
left_sq_x = -u_length/2 + sq_w/2 - 0.01  # -0.01 for overlap
left_sq_y = -u_width/2 + sq_h/2 - 0.01

result = (
    result.union(
        cq.Workplane("XY")
        .center(left_sq_x, left_sq_y)
        .rect(sq_w, sq_h)
        .extrude(sq_z)
    )
)

# Step 3: Add right square at the bottom right corner, slightly overlapping
right_sq_x = u_length/2 - sq_w/2 + 0.01  # +0.01 for overlap
right_sq_y = -u_width/2 + sq_h/2 - 0.01

result = (
    result.union(
        cq.Workplane("XY")
        .center(right_sq_x, right_sq_y)
        .rect(sq_w, sq_h)
        .extrude(sq_z)
    )
)

# Export as STL
result.val().exportStl("CoT.stl")