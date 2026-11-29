import cadquery as cq

# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134

# Leg dimensions
leg_size = 0.060403  # Square cross-section
leg_height = 0.75

# Create table top (centered at origin)
table_top = (
    cq.Workplane("XY")
    .box(length, width, top_thickness)
)

# Calculate positions for the legs (relative to the center)
x_offset = (length / 2) - (leg_size / 2)
y_offset = (width / 2) - (leg_size / 2)
z_leg = -(top_thickness / 2) - (leg_height / 2)  # Legs attach to bottom of tabletop

# Create leg at (x, y)
def create_leg(x, y):
    return (
        cq.Workplane("XY")
        .box(leg_size, leg_size, leg_height)
        .translate((x, y, z_leg))
    )

# Combine table top and legs
result = table_top
result = result.union(create_leg(+x_offset, +y_offset))
result = result.union(create_leg(+x_offset, -y_offset))
result = result.union(create_leg(-x_offset, +y_offset))
result = result.union(create_leg(-x_offset, -y_offset))

# Export as STL
result.val().exportStl("ToT.stl")