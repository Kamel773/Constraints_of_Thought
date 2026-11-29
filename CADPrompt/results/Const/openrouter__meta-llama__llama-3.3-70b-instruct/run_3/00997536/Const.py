from cadquery import cq

# Step 1: Create a sketch of a circle for the cylindrical object
outer_diameter = 0.988192
height = 0.75
inner_diameter = 0.79436
sides = 8

cylinder = (cq.Workplane("XY")
              .circle(outer_diameter / 2)
              .extrude(height)
              )

# Step 2 & 3: Create a sketch of a regular octagon for the hole and center it
octagon = (cq.Workplane("XY")
             .polygon(sides, inner_diameter / 2)
             )

# Step 4 & 5: Negatively extrude the octagonal sketch to create the hole within the cylinder
result = (cylinder
          - octagon.extrude(height)
          )

# Save the result as an STL file
result.val().exportStl("Const.stl")