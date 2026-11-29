# Import the necessary library
from cadquery import cq

# Create a new CadQuery assembly
asm = cq.Workplane("XY").rect(1, 1).extrude(1)

# Define the parameters
radius = 0.18
radius_inner =0.179
height = 0.750037
width = 0.0075
offset_x = -0.00375
offset_y = 0
offset_z = 0
final_x = 0.180047
final_y = -0.375015
final_z = 0
angle = 180

# Create a sketch of a minor sector of a circle on the XZ plane
sector = (cq.Sketch()
             .arc((0, 0), radius, startAngle=0, endAngle=180)
             .assemble()
             )

# Extrude the sketch along a path defined by a rectangle
path = (cq.Sketch()
          .rect(width, height, centered=(True, True))
          .translate((offset_x, offset_y))
          .assemble()
          )
obj = sector.extrude(path)

# Create a sketch of another sector with a marginally smaller radius
sector_inner = (cq.Sketch()
                  .arc((0, 0), radius_inner, startAngle=0, endAngle=180)
                  .assemble()
                  )

# Negatively extrude through the original object to cut out the inside
obj = obj.cut(sector_inner.extrude(path))

# Translate and rotate the final object
obj = obj.translate((final_x, final_y, final_z)).rotate((0, 0, 1), (0, 0, 0), angle)

# Save the output as an STL file
obj.val().exportStl('CoT.stl')