import cadquery as cq

# Table dimensions
surface_length = 1.5
surface_width = 0.32143
surface_height = 0.064286

# Leg dimensions
leg_length = 0.064286
leg_width = 0.32143
leg_height = 0.47129

# Leg offsets (1/3 in from ends)
leg1_x = (surface_length / 3) - (leg_length / 2)
leg2_x = surface_length - (surface_length / 3) - (leg_length / 2)
leg_y = 0  # legs are flush with width
leg_z = -leg_height  # legs start at bottom of tabletop

desk = (
    # Table surface
    cq.Workplane("XY")
    .box(surface_length, surface_width, surface_height)
    # Left leg
    .union(
        cq.Workplane("XY")
        .box(leg_length, leg_width, leg_height)
        .translate((leg1_x - surface_length/2 + leg_length/2, 0, -(surface_height/2 + leg_height/2)))
    )
    # Right leg
    .union(
        cq.Workplane("XY")
        .box(leg_length, leg_width, leg_height)
        .translate((leg2_x - surface_length/2 + leg_length/2, 0, -(surface_height/2 + leg_height/2)))
    )
)

desk.val().exportStl("ToT.stl")