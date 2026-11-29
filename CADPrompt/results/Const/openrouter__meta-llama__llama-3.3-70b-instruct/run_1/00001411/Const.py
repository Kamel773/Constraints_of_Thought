from cadquery import cq

# Create a cylinder with specified dimensions
result = (cq.Workplane('XY')
           .circle(0.014425)
           .extrude(1.5))

# Export the solid object as an STL file
result.val().exportStl("Const.stl")