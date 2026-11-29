import cadquery as cq

# Dimensions
base_length = 0.75  # length of the U base
u_width = 0.3       # internal width of the U
wall_thick = 0.15   # thickness of U walls
base_height = 0.15  # height (thickness) of bottom base
upright_height = 0.45  # height of the U walls
closure_extra = 0.45  # extra width for the closure piece

# 1. Create the base (bottom of U)
base = cq.Workplane('XY').box(base_length, wall_thick, base_height, centered=[True, True, False])

# 2. Create the two U walls (uprights)
# Position: centered on x, offset along y to sides of base
upright_y = (u_width / 2) + (wall_thick / 2)
upright = (
    cq.Workplane('XY')
    .box(wall_thick, u_width, upright_height, centered=[True, True, False])
    .translate([-(base_length/2 - wall_thick/2), 0, base_height])
    .union(
        cq.Workplane('XY')
        .box(wall_thick, u_width, upright_height, centered=[True, True, False])
        .translate([(base_length/2 - wall_thick/2), 0, base_height])
    )
)

# 3. Join walls to base
u_shape = base.union(upright)

# 4. Create the closure rectangle (the bridge across the open U)
closure_length = base_length + closure_extra  # wider than U's base
closure_height = wall_thick  # same as wall thickness
closure_z = base_height + upright_height - closure_height/2  # on top of uprights
closure = (
    cq.Workplane('XY')
    .box(closure_length, wall_thick, closure_height, centered=[True, True, False])
    .translate([0, 0, closure_z])
)

# 5. Position the closure at the open end of the U (along Y axis)
closure_y = (u_width / 2) + (wall_thick / 2)
closure = closure.translate([0, closure_y, 0])

# 6. Combine all components
bracket = u_shape.union(closure)

# Save as STL
bracket.val().exportStl("CoT_RS.stl")
