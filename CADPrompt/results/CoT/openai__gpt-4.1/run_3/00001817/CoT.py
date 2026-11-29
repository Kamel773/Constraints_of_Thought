import cadquery as cq

# Table top dimensions
length = 1.20302
width = 0.55872
top_height = 0.020134

# Leg dimensions
leg_size = 0.060403
leg_height = 0.75

# Create the tabletop
tabletop = (
    cq.Workplane("XY")
    .box(length, width, top_height)
)

# Calculate offsets for leg positions (from center to outer edge)
half_length = length / 2
half_width = width / 2
leg_offset_x = half_length - leg_size / 2
leg_offset_y = half_width - leg_size / 2

def leg_at(x, y):
    return (
        cq.Workplane("XY")
        .box(leg_size, leg_size, leg_height)
        .translate((x, y, -top_height/2 - leg_height/2))  # legs start at bottom of tabletop
    )

# Create all four legs
leg1 = leg_at( leg_offset_x,  leg_offset_y)
leg2 = leg_at(-leg_offset_x,  leg_offset_y)
leg3 = leg_at(-leg_offset_x, -leg_offset_y)
leg4 = leg_at( leg_offset_x, -leg_offset_y)

# Combine tabletop and legs
result = tabletop.union(leg1).union(leg2).union(leg3).union(leg4)

# Export to STL
result.val().exportStl("CoT.stl")
