import cadquery as cq

# Table top dimensions
length = 1.20302
width = 0.55872
top_thickness = 0.020134

# Leg dimensions
leg_size = 0.060403
leg_height = 0.75

# Offsets to position legs at corners
x_offset = (length / 2) - (leg_size / 2)
y_offset = (width / 2) - (leg_size / 2)

table = cq.Workplane("XY")
# Step 1: Create rectangular sketch for the table top
# Step 2: Extrude to thickness
result = table.rect(length, width).extrude(top_thickness)

# Step 3 + Create and position four legs
for x_sign in [1, -1]:
    for y_sign in [1, -1]:
        leg_center_x = x_sign * x_offset
        leg_center_y = y_sign * y_offset
        leg = (
            cq.Workplane("XY")
            .center(leg_center_x, leg_center_y)
            .rect(leg_size, leg_size)
            .extrude(-leg_height)
            .translate((0, 0, -top_thickness))
        )
        result = result.union(leg)

result.val().exportStl("MCTS_with_CoT.stl")