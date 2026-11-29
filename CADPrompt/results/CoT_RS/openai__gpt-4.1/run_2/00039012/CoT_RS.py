import cadquery as cq

# Dimensions in inches
inner_dia = 0.70248  # Pipe inner diameter
outer_dia = 0.825    # Flange outer diameter
pipe_height = 0.75   # Pipe height
flange_thick = 0.01125  # Flange thickness

# Step 1: Create the main pipe (hollow)
pipe = (
    cq.Workplane("XY")
    .circle(outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(pipe_height)
)

# Step 2: Create the thin flange at the base (only thin ring area)
# Flange is a thin disk with OD = outer_dia, ID = inner_dia
flange = (
    cq.Workplane("XY")
    .circle(outer_dia / 2)
    .circle(inner_dia / 2)
    .extrude(flange_thick)
)

# Step 3: Combine flange and pipe
result = flange.union(pipe.translate((0, 0, flange_thick)))

# Export
result.val().exportStl("CoT_RS.stl")