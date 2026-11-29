from cadquery import cq

# Define the dimensions
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75

# Calculate the inner diameter
inner_diameter = outer_diameter - 2 * wall_thickness

# Create a hollow cylinder
cylinder = (cq.Workplane("XY")
              .circle(outer_diameter / 2)
              .extrude(width)
              .faces("<Z")
              .circle(inner_diameter / 2)
              .extrude(width)
              .combine()
           )

# Calculate the dimensions of the box for cutting
box_height = outer_diameter
box_depth = outer_diameter
box_width = width

# Create a box for cutting
box = (cq.Workplane("XY")
         .rect(box_width, box_depth)
         .extrude(box_height)
         .translate((0, -box_depth / 2, width / 2))
      )

# Cut out a sector of the hollow cylinder using the box
result = cylinder.cut(box)

# Export the result as an STL file
result.val().exportStl("Const.stl")