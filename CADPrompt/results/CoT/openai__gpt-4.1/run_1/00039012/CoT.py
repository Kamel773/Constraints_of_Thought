import cadquery as cq

# Parameters (in inches)
inner_dia = 0.70248  # Inner diameter of pipe
outer_dia = 0.825    # Outer diameter of flange
pipe_height = 0.75   # Height of the pipe
flange_height = 0.01125  # Height (thickness) of the flange

# Step 1: Create the thin flange (outer circle)
flange = (
    cq.Workplane("XY")
    .circle(outer_dia/2)
    .circle(inner_dia/2)
    .extrude(flange_height)
)

# Step 2: Create the pipe (hollow cylinder)
pipe = (
    cq.Workplane("XY")
    .circle(inner_dia/2)
    .extrude(pipe_height)
)

# Step 3: Combine the flange and pipe
result = flange.union(pipe)

# Step 4: Export as STL
result.val().exportStl("CoT.stl")