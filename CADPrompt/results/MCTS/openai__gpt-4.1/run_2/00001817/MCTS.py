import cadquery as cq

# Tabletop dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134

# Leg dimensions
leg_size = 0.060403
leg_height = 0.75

# Calculate leg positions (center-to-center)
leg_offset_x = (length/2) - (leg_size/2)
leg_offset_y = (width/2) - (leg_size/2)

# Create tabletop
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(top_thickness)
)

# Add four legs, positioned at each corner under the tabletop
for x_sign in (-1, 1):
    for y_sign in (-1, 1):
        x = x_sign * leg_offset_x
        y = y_sign * leg_offset_y
        # Legs start at bottom of tabletop
        leg = (
            cq.Workplane("XY")
            .center(x, y)
            .workplane(offset=-leg_height)
            .rect(leg_size, leg_size)
            .extrude(leg_height)
        )
        result = result.union(leg)

# Export as STL
result.val().exportStl("MCTS.stl")