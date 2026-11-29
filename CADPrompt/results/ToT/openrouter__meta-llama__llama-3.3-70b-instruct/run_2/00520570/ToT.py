from cadquery import cq

cq = cq
# Define the parameters of the isosceles trapezoid
base_width = 0.767871
_top_width = 1.04978
height = 0.576632
length = 0.012814
# Create the isosceles trapezoid
trapezoid = (cq.Workplane("XY")
            .rect(base_width, length, centered=True)
            .extrude(_top_width - base_width, taper=45)
            .translate((0, 0, height))
            .rotate((0, 0, 0), (1, 0, 0), 90)
            .translate((0, 0, -height/2))
            .val())
# Save the trapezoid to an STL file
trapezoid.exportStl("ToT.stl")