from cadquery import cq

# Create the first rectangle
rect1 = (cq.Workplane("XY")
            .rect(0.475652, 0.049547)
            .extrude(0.317101)
            )

# Create the second rectangle
rect2 = (cq.Workplane("XY")
            .rect(0.475652, 0.198188)
            .extrude(0.317101)
            )

# Combine the two rectangles to form the tiered object
tiered_rect = rect1.union(rect2)

tiered_rect.val().exportStl("CoT_RS.stl")