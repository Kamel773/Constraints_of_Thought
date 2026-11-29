
from cadquery import cq

# Create the outer cylinder
outer_cylinder = (cq.Workplane("XY")
                    .circle(0.251911, forConstruction=False)
                    .extrude(0.75)
                    )

# Create the inner cylinder for hollow space
inner_cylinder = (cq.Workplane("XY")
                   .circle(0.213158, forConstruction=False)
                   .extrude(-0.710526)
                   )

# Create the hollow cylindrical object
bucket = outer_cylinder.cut(inner_cylinder)

# Create the horizontal cylindrical rod
rod = (cq.Workplane("XY")
       .circle(0.029605, forConstruction=False)
       .extrude(0.631579)
       .translate((0, -0.251911, 0.75 - 0.049342))
       .rotate((0, 0, 0), (1, 0, 0), 90)
       )

# Combine the bucket and the rod
result = bucket.union(rod)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")
   