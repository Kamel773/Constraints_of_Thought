from cadquery import cq

# Create the base rectangle
base_rect = cq.Workplane("XY").rect(0.5, 0.75).extrude(0.15)

# Create the upper rectangle
upper_rect = (cq.Workplane("XY")
                .rect(0.5, 0.35)
                .extrude(0.15)
                .translate((0, 0.2, 0.15)))

# Combine the two rectangles
tiered_rect = base_rect.union(upper_rect)

# Create a circular hole through the center of the upper block
hole = (cq.Workplane("XY")
         .circle(0.1)
         .extrude(-0.3)
         .translate((0, 0.2, 0)))

# Subtract the hole from the tiered rectangle
result = tiered_rect.cut(hole)

# Center the model at the origin
centered_result = result.translate((-0.25, -0.375, -0.075))

centered_result.val().exportStl("CoT.stl")