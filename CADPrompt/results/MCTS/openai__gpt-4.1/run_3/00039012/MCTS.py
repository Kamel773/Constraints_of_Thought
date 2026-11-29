import cadquery as cq

# Units in inches
d_inner = 0.70248  # Inner diameter of pipe
h_pipe = 0.75      # Height of the pipe
d_outer = 0.825    # Outer diameter of flange
h_flange = 0.01125 # Thickness of the flange

# 1. Sketch the inner circle (pipe) on the XY plane
pipe = (
    cq.Workplane("XY")
    .circle(d_inner/2)
    .extrude(h_pipe)
)

# 2. Sketch the outer flange circle, concentric, on the same base as the pipe
flange = (
    cq.Workplane("XY")
    .circle(d_outer/2)
    .circle(d_inner/2)  # Subtract inner circle for hollow
    .extrude(h_flange)
)

# 3. Combine flange and pipe
result = flange.union(pipe)

# Export as STL
result.val().exportStl("MCTS.stl")