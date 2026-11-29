# Import the necessary libraries
from cadquery import cq

# Define the dimensions
base_length = 1.19143
height = 0.85714
edge_radius = 0.094286
outer_diameter = 0.214604
hole_diameter = 0.094286
extrude_height = 0.085714

cut_off_height = height  # Position of the cut-off line from the base

# Create an isosceles triangle sketch
triangle = (cq.Sketch()
           .segment((0, 0), (base_length / 2, 0))
           .segment((base_length / 2, 0), (base_length / 2, height))
           .segment((base_length / 2, height), (-base_length / 2, height))
           .segment((-base_length / 2, height), (0, 0))
             )

# Round the bottom corners of the triangle
rounded_triangle = (triangle
                 .fillet((1,2), edge_radius)
                   )

# Cut off the top corner to create a flat edge
flat_edge = (rounded_triangle
            .vertex((-base_length / 2, height))
            .lineTo((base_length / 2, height))
              )

# Add small circular holes near each corner
holes = (flat_edge
       .vertex((base_length / 2, 0))
       .circle(hole_diameter / 2)
       .vertex((-base_length / 2, 0))
       .circle(hole_diameter / 2)
         )

# Extrude the sketch to create the 3D object
obj = (cq.Workplane("XY")
     .placeSketch(holes)
     .extrude(extrude_height)
       )

# Cut a rectangular section from the top flat edge
rectangular_cut = (obj
                .faces(">Z")
                .workplane()
                .rect(0.2, 0.1, forConstruction=True)
                .extrude(-0.05)
                .cutThruAll()
                  )

# Cut a cylindrical hole near the base center
if hasattr(cq, 'Assembly'):
    assembly = cq.Assembly()
else:
    print("cadquery has no attribute 'Assembly'")
    pass

cylindrical_hole = (rectangular_cut
                   .faces("<Z")
                   .workplane()
                   .circle(0.05)
                   .extrude(-extrude_height)
                   .cutThruAll()
                     )

# Rotate and translate the object as required
final_obj = (cylindrical_hole
           .rotate((0, 0, 0), (0, 0, 1), 45)
           .translate((1, 1, 1))
             )

# Save the final object as an STL file
final_obj.val().exportStl("CoT_RS.stl")
