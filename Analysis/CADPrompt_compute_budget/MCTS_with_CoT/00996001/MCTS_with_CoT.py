import cadquery as cq

# Parameters
col_width = 0.416667
hor_width = 0.083333
height = 0.475
hole_dia = 0.1375
# Let's define overall dimensions for the 'U'
leg_length = 1.0
inner_span = 0.75
# Calculate total width
u_total_width = col_width * 2 + inner_span

# 2D 'U'-shaped profile (sketch on XY-plane)
wp = cq.Workplane("XY")
# Start at bottom-left of left column
sketch = (
    wp.moveTo(-u_total_width/2, 0)
    .vLine(leg_length)
    .hLine(col_width)
    .vLine(-leg_length + hor_width)
    .hLine(inner_span)
    .vLine(leg_length - hor_width)
    .hLine(col_width)
    .vLine(-leg_length)
    .hLine(-u_total_width)
    .close()
)
# Extrude the 'U'-shaped profile
result = sketch.extrude(height)

# The horizontal surface is on the top face at z = height
# The center of the horizontal bar is at y = leg_length, x = 0
hole_face_z = height
hole_y = leg_length
hole_x = 0
# Make the hole centered on the horizontal bar
result = result.faces("<Z") \
    .workplane(centerOption="CenterOfMass") \
    .center(hole_x, hole_y) \
    .hole(hole_dia)

result.val().exportStl("MCTS_with_CoT.stl")