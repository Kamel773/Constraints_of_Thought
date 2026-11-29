import cadquery as cq

# Dimensions
base_length = 0.75  # length of the U base
u_width = 0.3       # inner width of the U
wall_thickness = 0.15
base_height = 0.15
upright_height = 0.45  # total height of uprights
closure_extra_width = 0.45  # how much wider the closure is compared to U
closure_thickness = wall_thickness

# 1. Create the U-shaped base (as a rectangle minus the inner cutout)
outer_length = base_length
outer_width = u_width + 2 * wall_thickness

# 2. Extrude the base
base = cq.Workplane("XY").rect(outer_length, outer_width).extrude(base_height)

# 3. Create uprights (two walls on each side of the U)
upright = (
    cq.Workplane("XY")
    .rect(wall_thickness, upright_height)
    .extrude(u_width)
)
# Position uprights at ends of the U
upright1 = (
    upright.rotate((1,0,0), (0,0,0), 90)
    .translate((-(base_length/2)+(wall_thickness/2), 0, base_height))
)
upright2 = (
    upright.rotate((1,0,0), (0,0,0), 90)
    .translate(((base_length/2)-(wall_thickness/2), 0, base_height))
)

# 4. Create the closure rectangle across the open end of the U
closure_length = base_length + closure_extra_width
closure = (
    cq.Workplane("XY")
    .rect(closure_length, closure_thickness)
    .extrude(u_width + 2*wall_thickness)
    .translate((0, (outer_width/2)-(closure_thickness/2), base_height))
)

# 5. Combine all parts
result = base.union(upright1).union(upright2).union(closure)

# Export as STL
result.val().exportStl("CoT_RS.stl")
