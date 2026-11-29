from cadquery import cq

cq = cq
# Create a new CadQuery assembly
result = (cq.Workplane("XY")
           # Create a 3D isosceles trapezoid
           .rect(0.767871/2, 0.012814/2)
           .extrude(0.576632)
           # Create a smaller trapezoid for subtraction
           .workplane(offset=-0.576632)
           .rect(1.04978/2, 0.012814/2)
           .extrude(0.576632)
           # Subtract the smaller trapezoid from the larger one
           .workplane(offset=0)
           .split(keepTop=True)
           # Rotate and translate for proper orientation
           .rotate((0,0,1), (0,0,0), 90)
           .translate((0, 0.283905, 0))
           )

# Export the result as an STL file
result.val().exportStl("ToT.stl")